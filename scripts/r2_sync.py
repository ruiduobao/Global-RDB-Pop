#!/usr/bin/env python3
"""Cloudflare R2 sync helper for Global-RDB-Pop.

Auth is read only from process environment (RDB_CLOUDFLARE_TOKEN or
CLOUDFLARE_API_TOKEN). The token is never printed or written to disk.

Large files (> CHUNK_BYTES) are uploaded as <=200 MiB parts under
"<key>.parts/part-00000..." plus "<key>.parts.json" with the original
SHA-256 and size, so the original file can be reassembled and verified.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import sys
import time
from pathlib import Path

import requests

DEFAULT_ACCOUNT_ID = "3535b5df443026dd4f0e2f0e45d8c918"
DEFAULT_BUCKET = "global-rdb-pop"
CHUNK_BYTES = 200 * 1024 * 1024  # 200 MiB, safely below REST API limits
API_BASE = "https://api.cloudflare.com/client/v4"


def get_token() -> str:
    token = os.environ.get("RDB_CLOUDFLARE_TOKEN") or os.environ.get("CLOUDFLARE_API_TOKEN")
    if not token:
        sys.exit("Missing RDB_CLOUDFLARE_TOKEN / CLOUDFLARE_API_TOKEN in process environment")
    return token.strip()


def sha256_file(path: Path) -> tuple[str, int]:
    h = hashlib.sha256()
    size = 0
    with path.open("rb") as f:
        while True:
            chunk = f.read(8 * 1024 * 1024)
            if not chunk:
                break
            h.update(chunk)
            size += len(chunk)
    return h.hexdigest(), size


class R2:
    def __init__(self, account: str, bucket: str, token: str):
        self.account = account
        self.bucket = bucket
        self.base = f"{API_BASE}/accounts/{account}/r2/buckets/{bucket}/objects"
        self.session = requests.Session()
        self.session.headers.update({"Authorization": f"Bearer {token}"})

    def put(self, key: str, data: bytes, content_type: str = "application/octet-stream") -> dict:
        last = None
        for attempt in range(4):
            try:
                r = self.session.put(
                    f"{self.base}/{key}",
                    data=data,
                    headers={"Content-Type": content_type},
                    timeout=300,
                )
                if r.status_code == 200:
                    return r.json()
                last = f"HTTP {r.status_code}"
                if r.status_code not in (408, 429, 500, 502, 503, 504):
                    break
            except requests.RequestException as exc:
                last = type(exc).__name__
            time.sleep(2 ** attempt)
        raise RuntimeError(f"PUT {key} failed: {last}")

    def list(self, prefix: str = "") -> list[dict]:
        out = []
        cursor = None
        while True:
            params = {"per_page": 1000}
            if prefix:
                params["prefix"] = prefix
            if cursor:
                params["cursor"] = cursor
            r = self.session.get(self.base, params=params, timeout=60)
            r.raise_for_status()
            d = r.json()
            if not d.get("success"):
                raise RuntimeError("list failed")
            res = d.get("result") or []
            out.extend(res)
            info = d.get("result_info") or {}
            if not info.get("is_truncated"):
                break
            cursor = info.get("cursor")
        return out

    def get_bytes(self, key: str, max_bytes: int = 16 * 1024 * 1024) -> bytes:
        r = self.session.get(f"{self.base}/{key}", timeout=120)
        r.raise_for_status()
        if len(r.content) > max_bytes:
            raise RuntimeError(f"GET {key} too large")
        return r.content

    def delete(self, key: str) -> None:
        r = self.session.delete(f"{self.base}/{key}", timeout=60)
        if r.status_code not in (200, 204, 404):
            raise RuntimeError(f"DELETE {key} HTTP {r.status_code}")


def iter_files(path: Path):
    if path.is_file():
        yield path, path.name
    else:
        for p in sorted(path.rglob("*")):
            if p.is_file():
                yield p, str(p.relative_to(path))


def upload_file(r2: R2, key: str, path: Path, existing: dict[str, int], chunk_bytes: int) -> dict:
    digest, size = sha256_file(path)
    if size <= chunk_bytes:
        if existing.get(key) == size:
            return {"key": key, "bytes": size, "sha256": digest, "status": "exists"}
        data = path.read_bytes()
        r2.put(key, data)
        return {"key": key, "bytes": size, "sha256": digest, "status": "uploaded"}
    manifest_key = key + ".parts.json"
    parts = []
    n = (size + chunk_bytes - 1) // chunk_bytes
    for i in range(n):
        start = i * chunk_bytes
        end = min(size, start + chunk_bytes)
        part_key = f"{key}.parts/part-{i:05d}"
        with path.open("rb") as f:
            f.seek(start)
            data = f.read(end - start)
        part_sha = hashlib.sha256(data).hexdigest()
        if existing.get(part_key) == len(data):
            status = "exists"
        else:
            r2.put(part_key, data)
            status = "uploaded"
        parts.append({"part": i, "key": part_key, "bytes": len(data), "sha256": part_sha, "status": status})
    manifest = {
        "original_key": key,
        "original_name": path.name,
        "bytes": size,
        "sha256": digest,
        "chunk_bytes": chunk_bytes,
        "parts": parts,
    }
    r2.put(manifest_key, json.dumps(manifest, ensure_ascii=False).encode("utf-8"), "application/json")
    return {"key": key, "bytes": size, "sha256": digest, "parts": n, "status": "uploaded"}


def cmd_upload(args):
    token = get_token()
    r2 = R2(args.account, args.bucket, token)
    existing = {o["key"]: int(o["size"]) for o in r2.list(args.prefix)}
    root = Path(args.path)
    results = []
    for p, rel in iter_files(root):
        key = "/".join(x.strip("/") for x in (args.prefix, rel) if x.strip("/"))
        res = upload_file(r2, key, p, existing, args.chunk_bytes)
        results.append(res)
        print(json.dumps(res, ensure_ascii=False), flush=True)
    print(json.dumps({"count": len(results), "total_bytes": sum(r["bytes"] for r in results)}, ensure_ascii=False))


def cmd_list(args):
    token = get_token()
    r2 = R2(args.account, args.bucket, token)
    objs = r2.list(args.prefix)
    for o in objs:
        print(f"{o['key']}\t{o['size']}\t{o.get('last_modified','')}")
    print(f"# objects={len(objs)} bytes={sum(int(o['size']) for o in objs)}", file=sys.stderr)


def cmd_manifest(args):
    token = get_token()
    r2 = R2(args.account, args.bucket, token)
    objs = r2.list(args.prefix)
    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open("w", encoding="utf-8") as f:
        f.write("key,bytes,last_modified,etag\n")
        for o in sorted(objs, key=lambda x: x["key"]):
            f.write(f"{o['key']},{o['size']},{o.get('last_modified','')},{o.get('etag','')}\n")
    print(f"wrote {out} ({len(objs)} objects)")


def cmd_reassemble(args):
    token = get_token()
    r2 = R2(args.account, args.bucket, token)
    key = args.key
    manifest = json.loads(r2.get_bytes(key + ".parts.json").decode("utf-8"))
    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    h = hashlib.sha256()
    size = 0
    with out.open("wb") as f:
        for part in manifest["parts"]:
            data = r2.get_bytes(part["key"], max_bytes=part["bytes"] + 1)
            if hashlib.sha256(data).hexdigest() != part["sha256"]:
                sys.exit(f"part hash mismatch: {part['key']}")
            f.write(data)
            h.update(data)
            size += len(data)
    if size != manifest["bytes"] or h.hexdigest() != manifest["sha256"]:
        sys.exit("reassembled file failed size/sha256 verification")
    print(json.dumps({"out": str(out), "bytes": size, "sha256": h.hexdigest()}))


def cmd_put_small(args):
    token = get_token()
    r2 = R2(args.account, args.bucket, token)
    path = Path(args.path)
    digest, size = sha256_file(path)
    r2.put(args.key, path.read_bytes(), args.content_type)
    print(json.dumps({"key": args.key, "bytes": size, "sha256": digest}))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--account", default=os.environ.get("R2_ACCOUNT_ID", DEFAULT_ACCOUNT_ID))
    ap.add_argument("--bucket", default=os.environ.get("R2_BUCKET", DEFAULT_BUCKET))
    sub = ap.add_subparsers(dest="cmd", required=True)

    up = sub.add_parser("upload")
    up.add_argument("--prefix", required=True)
    up.add_argument("--path", required=True)
    up.add_argument("--chunk-bytes", type=int, default=CHUNK_BYTES)
    up.set_defaults(func=cmd_upload)

    ls = sub.add_parser("list")
    ls.add_argument("--prefix", default="")
    ls.set_defaults(func=cmd_list)

    mf = sub.add_parser("manifest")
    mf.add_argument("--prefix", default="")
    mf.add_argument("--out", required=True)
    mf.set_defaults(func=cmd_manifest)

    re = sub.add_parser("reassemble")
    re.add_argument("--key", required=True)
    re.add_argument("--out", required=True)
    re.set_defaults(func=cmd_reassemble)

    ps = sub.add_parser("put-small")
    ps.add_argument("--key", required=True)
    ps.add_argument("--path", required=True)
    ps.add_argument("--content-type", default="application/octet-stream")
    ps.set_defaults(func=cmd_put_small)

    args = ap.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()

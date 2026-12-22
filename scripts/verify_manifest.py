#!/usr/bin/env python3
"""Verify collection_manifest.json against local files (bytes + sha256).

Usage: python3 scripts/verify_manifest.py [manifest.json] [--root DIR]
Default root is three levels above metadata/collection_manifest.json
(i.e. /workspace/global-rdb-pop where data/ lives).
"""
import argparse
import hashlib
import json
import sys
from pathlib import Path


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(8 * 1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("manifest", nargs="?", default="metadata/collection_manifest.json")
    ap.add_argument("--root", default=None)
    args = ap.parse_args()
    manifest_path = Path(args.manifest).resolve()
    root = Path(args.root).resolve() if args.root else manifest_path.parent.parent.parent
    data = json.loads(manifest_path.read_text(encoding="utf-8"))
    checked = ok = failed = missing = 0
    for item in data.get("files", []):
        checked += 1
        p = root / item["local_path"]
        if not p.exists():
            missing += 1
            print(f"MISSING {item['local_path']}")
            continue
        size = p.stat().st_size
        digest = sha256_file(p)
        if size != item["bytes"] or digest != item["sha256"]:
            failed += 1
            print(f"MISMATCH {item['local_path']} size={size}/{item['bytes']} sha={digest[:12]}/{item['sha256'][:12]}")
        else:
            ok += 1
    print(json.dumps({"checked": checked, "ok": ok, "failed": failed, "missing": missing}))
    sys.exit(0 if failed == 0 and missing == 0 else 1)


if __name__ == "__main__":
    main()

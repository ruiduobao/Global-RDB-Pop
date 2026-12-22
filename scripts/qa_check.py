#!/usr/bin/env python3
"""Lightweight QA checks on repository metadata and WDI tables."""
import csv
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
META = ROOT / "metadata"


def main():
    issues = []
    sources = list(csv.DictReader((META / "sources.csv").open(encoding="utf-8")))
    if len(sources) < 5:
        issues.append("sources.csv has too few rows")
    manifest = json.loads((META / "collection_manifest.json").read_text(encoding="utf-8"))
    files = manifest.get("files", [])
    if not files:
        issues.append("collection_manifest has no files")
    for f in files:
        for key in ("source_id", "local_path", "r2_key", "bytes", "sha256", "license"):
            if key not in f:
                issues.append(f"manifest file missing {key}: {f.get('local_path')}")
        if len(f.get("sha256", "")) != 64:
            issues.append(f"bad sha256: {f.get('local_path')}")
    rows = list(csv.DictReader((META / "wdi_population_1992_2025.csv").open(encoding="utf-8")))
    ex = list(csv.DictReader((META / "wdi_population_excluding_china.csv").open(encoding="utf-8")))
    if len(rows) != 9044:
        issues.append(f"wdi rows {len(rows)} != 9044")
    if len(ex) != 8942:
        issues.append(f"wdi excluding rows {len(ex)} != 8942")
    if any(r["iso3"] in ("CHN", "HKG", "MAC", "TWN") for r in ex):
        issues.append("china code present in excluding csv")
    years = sorted({int(r["year"]) for r in rows})
    if years[0] != 1992 or years[-1] != 2025:
        issues.append(f"wdi year range {years[0]}-{years[-1]}")
    flagged = sorted({r["iso3"] for r in rows if r["exclude_china_flag"] == "1"})
    if flagged != ["CHN", "HKG", "MAC"]:
        issues.append(f"flagged codes {flagged}")
    print(json.dumps({"ok": not issues, "issues": issues, "sources": len(sources), "manifest_files": len(files)}, ensure_ascii=False))
    sys.exit(0 if not issues else 1)


if __name__ == "__main__":
    main()

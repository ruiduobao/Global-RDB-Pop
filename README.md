# Global-RDB-Pop

[中文入口](README.zh-CN.md)

Global population and population density data project (1992–present, **China excluded**). Sister project of [Global-RDB-GDP](https://github.com/ruiduobao/Global-RDB-GDP), preparing data and metadata for future population + GDP layers on `gtamap.org`.

- Current version: **v0.2.0** (2026-12-22); previous **v0.1.0** retained in the separate R2 bucket `global-rdb-pop` (read-only).
- Data window: **1992–present** (actual years differ by source; see [metadata/sources.csv](metadata/sources.csv) and [docs/coverage.md](docs/coverage.md)).
- Spatial scope: global; **China (CHN, HKG, MAC, TWN) is NOT covered by these global products** — Ruiduobao already has better China population data, and global products must not overwrite or replace China.
- Large data: Cloudflare R2 bucket **`global-rdb-pop-v0-2-0`** (new independent bucket for v0.2.0). GitHub holds metadata, docs, scripts and small tables only.
- No online website was modified; GTAMAP China border was not changed.

## v0.2.0 data status

**Collected and verified**
- **HYDE 3.3 baseline** (5 arcmin; **1992–2023 annual**, corrected from v0.1.0's misread 1992–2021; 2023 is latest release year and may be model-estimated) — population + population density NetCDF.
- **HYDE China-excluded derived layer** (1992–2023): annual world/China/excluding-China statistics CSV + density NetCDF with China masked to NoData (-9999).
- **WorldPop Global 2000–2020 1km Aggregated (unconstrained, DOI 10.5258/SOTON/WP00647)**: 2000, 2010, 2020 GeoTIFFs (1 km, 43200×18720, float32, WGS84), verified size/TIFF/SHA-256.
- **WorldPop Global2 2015–2030 R2025A v1 1km constrained (alpha, DOI 10.5258/SOTON/WP00845)**: 2021–2024 annual estimates/projections aligned to UN WPP 2024 (NOT census observations).
- **Kontur Population 2026-12-01** (400 m H3 single snapshot, CC BY).
- **World Bank WDI** national annual total population 1992–2025 and population density 1992–2024 (2025 density all null; CHN/HKG/MAC flagged and removed, TWN absent in source and not fabricated).
- **Natural Earth 1:10m Admin 0 China exclusion mask** (CHN/HKG/MAC/TWN, geometry unmodified).

**Gaps (documented, not fabricated)**
- **JRC GHSL GHS-POP R2023A 1km/100m**: JRC official FTP is temporarily unavailable (301→403 HTML 919 B, “temporarily unavailable until 4 January”); 0/12 files downloaded. Retry after 2027-01-04.
- WorldPop 2000–2020 years 2001–2019; WorldPop 100m global mosaic (~70–75 GB/year).
- CIESIN SEDAC GPW v4.11 (SEDAC TLS unreachable).
- ORNL LandScan (license restricts redistribution; metadata only).
- Meta Data for Good 30m (access/terms unverified); UN WPP 2024, Kontur historical snapshots (metadata verified, not downloaded).

## Read next

- [Data sources](docs/sources.md), [DATA_LICENSES.md](DATA_LICENSES.md), [correction log](metadata/correction_log.json), [QA report](metadata/qa_report.json)
- [Methods and units](docs/methods.md), [China exclusion](docs/china-exclusion.md)
- [Coverage](docs/coverage.md), [gaps and next steps](docs/gaps-and-next-steps.md)
- [R2 layout and new-bucket policy](docs/r2-layout.md), [versioning](docs/versioning.md), [gtamap.org integration plan](docs/gtamap-integration.md)
- [Collection manifest](metadata/collection_manifest.json), [sources.csv](metadata/sources.csv), [coverage.csv](metadata/coverage.csv), [R2 manifest](metadata/r2_manifest.csv), [HYDE China-excluded stats](metadata/hyde_excl_china_stats_1992_2023.csv)

## License

Repository code is not granted an additional license at this time. Source data follow their respective licenses and attribution requirements; see [DATA_LICENSES.md](DATA_LICENSES.md). This repository contains no keys or tokens.

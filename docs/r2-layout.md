# R2 存储布局与同步 / R2 layout

- Cloudflare 账号：`3535b5df443026dd4f0e2f0e45d8c918`（只写账号 ID，不写令牌）
- **每个版本使用独立桶，旧桶只读保留，绝不覆盖或删除旧对象：**
  - `v0.1.0` → 桶 `global-rdb-pop`（2026-12-22T10:26:31Z 创建；55 对象 + `CURRENT.json`，约 3.99 GB；保持原样）。
  - `v0.2.0` → 桶 `global-rdb-pop-v0-2-0`（新建，前缀 `v0.2.0/`）。
  - 以后每个大版本新建 `global-rdb-pop-vX.Y.Z`（或明确记录的新桶名），不复用/覆盖旧桶。
- 认证：仅从进程环境变量读取令牌；仓库、日志、报告中不出现令牌。

## v0.2.0 对象前缀

```
v0.2.0/
  upstream/
    worldpop/...           # WorldPop 2000-2020 1km (2000/2010/2020)
    worldpop_r2025a/...    # WorldPop R2025A 1km (2021-2024, estimates/projections)
    hyde/...               # HYDE 3.3 population / population_density NetCDF
    kontur/...             # Kontur 2026-12-01 400m H3 GeoPackage
    wdi/...                # World Bank WDI raw JSON
    china_mask/...         # Natural Earth 中国排除掩膜（原始几何，不改边界）
    ghsl/...               # 仅 GHSL copyright.txt（JRC 停服，无栅格）
  derived/
    hyde/
      hyde_excl_china_stats_1992_2023.csv
      hyde_population_density_excl_china_1992_2023.nc  # 中国置 -9999 NoData
      china_mask_hyde_5min.npz
      china_mask_hyde_5min_meta.json
  tables/
    wdi_population_1992_2025.csv
    wdi_population_excluding_china.csv
  metadata/
    collection_manifest.json, sources.csv, coverage.csv, qa_report.json,
    correction_log.json, r2_manifest.csv, ...
  docs/
    ...（README、DATA_LICENSES、CHANGELOG、docs/*.md）
CURRENT.json               # {"current":"v0.2.0", "bucket":"global-rdb-pop-v0-2-0", ...}
```

## 大文件分片

Cloudflare R2 REST API 单对象上传限制较严，超过 200 MiB（209,715,200 B）的文件由 `scripts/r2_sync.py` 按 200 MiB 切片上传：

```
v0.2.0/upstream/kontur/kontur_population_20261201.gpkg.gz.parts/part-00000...
v0.2.0/upstream/kontur/kontur_population_20261201.gpkg.gz.parts.json
```

- `collection_manifest.json` 中每个文件新增 `storage_mode`（`single_object` 或 `chunked_parts`）与 `r2_key`；分片文件另记录 `parts_manifest_key`（`<r2_key>.parts.json`），下游不能直接 GET 单体 key，应读取 `.parts.json` 并按分片重组或使用 `scripts/r2_sync.py reassemble`。
- `.parts.json` 记录原文件字节数、SHA-256、分片大小与各分片 SHA-256。

## 同步命令

```bash
# 上传单个目录/文件（令牌只从环境变量读取）
python3 scripts/r2_sync.py --bucket global-rdb-pop-v0-2-0 upload --prefix v0.2.0/upstream/worldpop --path data/raw/worldpop

# 列出并核对
python3 scripts/r2_sync.py --bucket global-rdb-pop-v0-2-0 list --prefix v0.2.0/

# 生成 r2_manifest.csv（新桶）
python3 scripts/r2_sync.py --bucket global-rdb-pop-v0-2-0 manifest --prefix v0.2.0/ --out metadata/r2_manifest.csv

# 回读抽验分片文件
python3 scripts/r2_sync.py --bucket global-rdb-pop-v0-2-0 reassemble --key v0.2.0/upstream/hyde/population.nc --out /tmp/verify_population.nc
```

## 公开访问

本轮只创建新桶并上传，**未开启公共访问、未绑定自定义域名、未改 `global-rdb-pop` 旧桶、未改 `gtamap` 桶或线上站点**。后续接入 gtamap.org 时，建议通过独立自定义域名（例如 `pop-data.gtamap.org`）或 Worker 暴露，只公开 `derived/` 下经中国排除的 COG/PMTiles/统计表，`upstream/` 保持私有或仅作归档。

## v0.1.0 旧桶说明（只读）

- 桶 `global-rdb-pop` 内 `v0.1.0/` 保持 2026-12-22 上传的 55 个对象，根 `CURRENT.json` 未改动；本轮不执行任何 put/delete 到该桶。
- 旧桶内的 HYDE 文件内容本身不变（1992–2023 数据一致），只是旧元数据对年份的文字描述有误；纠错信息记录在 v0.2.0 与新报告中。

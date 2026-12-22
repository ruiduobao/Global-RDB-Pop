# R2 存储布局与同步 / R2 layout

- Cloudflare 账号：`3535b5df443026dd4f0e2f0e45d8c918`（只写账号 ID，不写令牌）
- 桶名：`global-rdb-pop`
- 创建时间：2026-12-22T10:26:31Z
- 认证：仅从进程环境变量读取令牌；仓库、日志、报告中不出现令牌。

## 对象前缀

```
v0.1.0/
  upstream/
    ghsl_1km/...           # GHS-POP R2023A 1km zip（1975–2030）
    ghsl_100m/...          # GHS-POP R2023A 100m zip（1990/2000/2020）
    worldpop/...           # WorldPop 1km 基准年 GeoTIFF
    hyde/...               # HYDE 3.3 population / population_density NetCDF
    kontur/...             # Kontur 2026-12-01 400m H3 GeoPackage
  tables/
    wdi_population_1992_2025.csv
    wdi_population_excluding_china.csv
  metadata/
    manifest.json
    sources.csv
    r2_manifest.csv
  derived/                 # 后续中国排除后的 COG/瓦片/统计
CURRENT.json               # {"version":"v0.1.0", ...}
```

## 大文件分片

Cloudflare R2 REST API 单对象上传限制较严，超过 200 MiB 的文件由 `scripts/r2_sync.py` 按 200 MiB 切片上传：

```
v0.1.0/upstream/ghsl_100m/GHS_POP_E1990_....zip.parts/part-00000
...
```

同时上传 `*.parts.json`（记录原文件字节数、SHA-256、分片大小、分片列表）。`scripts/r2_sync.py reassemble` 可按清单还原原文件并校验 SHA-256。小于阈值的文件直接按原路径上传。

## 同步命令

```bash
# 上传单个目录/文件（令牌只从环境变量读取）
python3 scripts/r2_sync.py upload --bucket global-rdb-pop --prefix v0.1.0/upstream/ghsl_1km --path /workspace/global-rdb-pop/data/raw/ghsl_1km

# 列出并核对
python3 scripts/r2_sync.py list --bucket global-rdb-pop --prefix v0.1.0/

# 生成 r2_manifest.csv
python3 scripts/r2_sync.py manifest --bucket global-rdb-pop --prefix v0.1.0/ --out metadata/r2_manifest.csv
```

## 公开访问

本轮只创建桶并上传，**未开启公共访问、未绑定自定义域名、未改 gtamap 桶或线上站点**。后续接入 gtamap.org 时，建议通过独立自定义域名（例如 `pop-data.gtamap.org`）或 Worker 暴露，只公开 `vX.Y.Z/derived/` 下经中国排除的 COG/PMTiles/统计表，原始 `upstream/` 保持私有或仅作归档。

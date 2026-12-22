# 数据来源与缺口 / Sources

所有条目均给出具体来源、下载地址、许可与核实状态；机读表见 [metadata/sources.csv](../metadata/sources.csv)，逐文件字节与 SHA-256 见 [metadata/collection_manifest.json](../metadata/collection_manifest.json)，纠错记录见 [metadata/correction_log.json](../metadata/correction_log.json) 与 [metadata/qa_report.json](../metadata/qa_report.json)。**没有捏造任何数据或年份。**

## v0.2.0 已收集并通过校验

### 1. HYDE 3.3 baseline（逐年人口与人口密度，5 arcmin，1992–2023）

- 提供方：PBL Netherlands Environmental Assessment Agency & Utrecht University；使用 Pastclim 在 Zenodo 的未修改镜像。
- 版本：`hyde33_c7_base_mrt2023`，Zenodo 记录 23208896（DOI `10.5281/zenodo.23208896`）；原始数据 DOI `10.24416/UU01-94FNH0`（Utrecht University Yoda）。
- 下载地址：
  - `https://zenodo.org/api/records/23208896/files/population.nc/content`
  - `https://zenodo.org/api/records/23208896/files/population_density.nc/content`
- 文件：`population.nc` 660,075,324 B（MD5 `3c2fbc318a7016a1cae8c35f81ce044d`，与 Zenodo 一致）；`population_density.nc` 661,289,172 B（MD5 `6259bc8fbdd425787f8bc1dfcb87381c`，与 Zenodo 一致）。
- **实际覆盖（v0.2.0 纠错）**：126 个时间步，最早约公元前 10000 年；1950–2023 为逐年（index 52–125），最后一步 `time` 用 `calendar='365_day'` 解码为 **2023-05-01**。因此 **1992–2023 逐年可用**（index 94–125）。v0.1.0 用标准日历解码误记为 1992–2021（闰年偏移），已在 v0.2.0 更正。**2023 是数据发布时最后一年，可能是模型估计/外推，不是人口普查实测。**
- 网格：4320 × 2160（5 arcmin，EPSG:4326）；变量 `population`（capita）与 `population_density`（capita_per_km²）。
- 许可：文件全局属性写 **CC BY 3.0**；Zenodo 镜像记录写 CC BY 4.0。两者均允许再分发，本项目保守按 CC BY 3.0 记录并同时注明镜像记录。
- 中国：上游全球栅格含中国；项目使用前必须应用中国排除掩膜（见 [china-exclusion.md](china-exclusion.md)）。
- 本地路径：`data/raw/hyde/population.nc`、`data/raw/hyde/population_density.nc`。

#### 派生层：HYDE 中国排除统计与密度 NetCDF（1992–2023）

- 由 `pop-v2-china-derived` 子 agent 用 Natural Earth CHN/HKG/MAC/TWN 排除掩膜栅格化到 HYDE 5 arcmin 网格（137,476 个像元，约 9.41M km²），逐时间步低内存计算，主进程复核并扩展到 2022–2023。
- 文件：`data/derived/hyde_china_excluded/hyde_excl_china_stats_1992_2023.csv`（32 行：year, global_total_incl_china, china_total, world_excl_china_total, china_share 等）；`hyde_population_density_excl_china_1992_2023.nc`（time=32，中国范围像元置 `-9999` NoData，165,705,254 B）；`china_mask_hyde_5min.npz` 与 meta JSON。
- QA：密度一致性与切片回读通过（1992/2000/2010/2021/2023 掩膜内全为 -9999，掩膜外与源逐值相等）；统计逐年满足 global = china + world_excl_china；密度×面积总量比人口数高约 6–8%（以 `population.nc` 为准，指数/网格差异已记录）。

### 2. WorldPop Global 2000–2020 1km Aggregated（2000/2010/2020）

- 提供方：WorldPop, University of Southampton；官方数据集标题 Unconstrained global mosaics 2000–2020 (1km)，DOI `10.5258/SOTON/WP00647`。
- 下载地址：`https://data.worldpop.org/GIS/Population/Global_2000_2020/{YEAR}/0_Mosaicked/ppp_{YEAR}_1km_Aggregated.tif`
- 已下载并通过校验：**2000**（1,165,526,326 B）、**2010**（1,166,523,843 B）、**2020**（869,715,253 B）；全球 mosaicked GeoTIFF，1 km（30 arcsec，EPSG:4326），图像尺寸 43200×18720、float32 单波段，人口数（人/像元）。服务器忽略 Range，必须单流下载。
- 许可：CC BY 4.0（WorldPop FAQ：<https://creativecommons.org/licenses/by/4.0/>）；引用 WorldPop, University of Southampton。
- 缺口：2001–2019 其余年份未下载；100m 全球 mosaic VRT zip 约 70–75GB/年，因体积未下载。
- 中国：上游全球文件含中国；项目使用前必须应用排除掩膜。
- 本地路径：`data/raw/worldpop/ppp_{2000,2010,2020}_1km_Aggregated.tif`。

### 3. WorldPop Global2 2015–2030 R2025A v1 1km constrained（2021–2024）

- 提供方：WorldPop, University of Southampton。
- 版本：R2025A v1（alpha 公开版），DOI `10.5258/SOTON/WP00845`（1km）/ `10.5258/SOTON/WP00839`（100m）；发布说明指示其年度值与 UN WPP 2024 对齐。
- 下载地址：`https://data.worldpop.org/GIS/Population/Global_2015_2030/R2025A/{YEAR}/0_Mosaicked/v1/1km/constrained/global_pop_{YEAR}_CN_1km_R2025A_v1.tif`
- 已下载并通过校验：**2021**（289,109,861 B）、**2022**（289,184,047 B）、**2023**（289,221,605 B）、**2024**（289,380,599 B）；1 km（30 arcsec，EPSG:4326）。
- **重要限制**：R2025A 是 **alpha 公开版的年度估计/投影（与 UN WPP 2024 对齐）**，不是人口普查实测；2025–2030 为投影年份，本轮未下载、不采用为实测。与 Global_2000_2020 是不同产品版本，不可无说明混用。
- 许可：CC BY 4.0；引用 WorldPop, University of Southampton。
- 中国：上游含中国；项目使用前必须应用排除掩膜。
- 本地路径：`data/raw/worldpop_r2025a/global_pop_{2021..2024}_CN_1km_R2025A_v1.tif`。

### 4. Kontur Population 2026-12-01（400m H3 六边形，单期快照）

- 提供方：Kontur；通过 Humanitarian Data Exchange（HDX）分发；数据集 `kontur-population-dataset`。
- 下载地址：`https://geodata-eu-central-1-kontur-public.s3.amazonaws.com/kontur_datasets/kontur_population_20261201.gpkg.gz`
- 文件：2,645,955,734 B（与 HDX resource size 一致；`gzip -t` 通过）；字段 `fid`、`h3`、`population`（六边形内总人口）、`geom`（EPSG:3857 多边形）。
- 覆盖：仅 2026-12-01 单期快照，不是 1992 至今时间序列。
- 许可：HDX API `license_id=cc-by`、`license_title=Creative Commons Attribution International (CC BY)`；**API 未写版本号**，按 CC BY 记录。
- 注意事项：HDX caveats 说明主要面向可视化；分析前核对适用性。
- 中国：上游含中国；项目使用前必须应用排除掩膜。
- 本地路径：`data/raw/kontur/kontur_population_20261201.gpkg.gz`。

### 5. World Bank WDI 国家年度人口与人口密度统计（1992–2025 总人口 / 1992–2024 密度）

- 提供方：World Bank（World Development Indicators）；指标 `EN.POP.DNST`、`SP.POP.TOTL`。
- 下载地址（2026-12-22 下载；API `lastupdated=2026-12-16`）：
  - `https://api.worldbank.org/v2/country/all/indicator/EN.POP.DNST?format=json&per_page=20000`
  - `https://api.worldbank.org/v2/country/all/indicator/SP.POP.TOTL?format=json&per_page=20000`
  - `https://api.worldbank.org/v2/country?format=json&per_page=500`
- 文件：`wdi_population_1992_2025.csv`（9,044 行，266 个实体 = 217 国家/地区 + 49 聚合区域，1992–2025）；`wdi_population_excluding_china.csv`（8,942 行）。
- 中国处理：World Bank API 中 `CHN`、`HKG`、`MAC` 各 34 行，共 102 行，标记 `exclude_china_flag=1`；**`TWN` 在 World Bank API 中不存在（0 行），未捏造**。
- 注意：`population_total` 仅聚合实体 `XY` 每年为空（34 行，含 2025 年 1 行）；**`population_density` 在 2025 年全部 266 个实体为空，2024 年有 52 个为空**，因此密度实际可用年份为 1992–2024（仍有零星空缺），总人口可用至 2025。
- 许可：CC BY 4.0 + World Bank Dataset Terms（署名、不得使用标志或暗示背书）。
- 本地路径：`data/tables/`、`data/raw/wdi/`。

### 6. 中国排除掩膜（Natural Earth 1:10m Admin 0）

- 来源：Natural Earth `ne_10m_admin_0_countries`（v5.1.1，public domain）；下载地址 `https://naturalearth.s3.amazonaws.com/10m_cultural/ne_10m_admin_0_countries.zip`。
- 输出：`china_exclusion_mask.geojson`（CHN、HKG、MAC、TWN 原始几何合集）、`china_exclusion_mask_chn_only.geojson`（仅 CHN）；几何均有效、未手工修改顶点。
- 用途：仅作数据排除；不代表国界主张，不用于改 GTAMAP 边界。

## 未完成/受限来源（如实登记，未计入已收集）

| 来源 | 年份/时间步 | 分辨率 | 许可 | 状态与缺口 |
|---|---|---|---|---|
| JRC GHS-POP R2023A 1km（`54009_1000`） | 1975–2030，5 年（12 epoch） | 1 km | CC BY 4.0 | **v0.2.0 实测 GHSL 官方 FTP 停服**：HTTP 301 → `joint-research-centre.ec.europa.eu/temporary-unavailability-services_en` → HTTP 403，919 B HTML 公告 “This service is temporarily unavailable until 4 January.”；0/12 下载，仅保留 `copyright.txt`；2027-01-04 后重试并校验。 |
| JRC GHS-POP R2023A 100m（`54009_100`） | 1975–2030，5 年 | 100 m | CC BY 4.0 | 同一 JRC 停服阻塞；0 下载；WGS84 3 arcsec 版（9.4GB/epoch）未下载。 |
| CIESIN SEDAC GPW v4.11 | 2000/2005/2010/2015/2020 | 30 arcsec | CC BY 4.0 | 2026-12-22 复测仍不可达：DNS 198.18.128.53；HTTPS curl exit 35 “Send failure: Broken pipe”，HTTP:80 exit 52；未下载；2000 起不覆盖 1992–1999。 |
| ORNL LandScan Global | 1998–至今逐年 | 1 km | 受限，不能再分发 | 仅登记元数据，不下载、不上传 R2；1998 起不覆盖 1992–1997。 |
| Meta Data for Good 高分辨率人口图 | 各国不一（多为 2019–2022 快照） | 30 m | 条款/访问待核实 | 仅登记；未下载。 |
| UN WPP 2024 | 1950–2100 | 国家年度统计 | **CC BY 3.0 IGO**（官方 downloads.json 页脚核实） | 元数据已核实，未下载；含投影年份，采用时需区分估计/投影并排除中国。 |
| Kontur 历史快照 | 2020-03-11、2020-09-28、2021-11-09、2022-06-30、2023-11-01 | 400m H3 | CC BY（HDX cc-by，无版本号） | 仅元数据核实（HDX package_show 列出 6 个资源）；2020-09-28 HDX size=0 且 HTTPS HEAD SSL EOF；未下载。 |

## 许可与署名

详见 [DATA_LICENSES.md](../DATA_LICENSES.md)。再分发时须保留来源、版本、许可与修改说明，不暗示提供方背书。

# 数据来源与缺口 / Sources

所有条目均给出具体来源、下载地址、许可与核实状态；机读表见 [metadata/sources.csv](../metadata/sources.csv)，逐文件字节与 SHA-256 见 [metadata/collection_manifest.json](../metadata/collection_manifest.json)，纠错记录见 [metadata/qa_report.json](../metadata/qa_report.json)。**没有捏造任何数据或年份。**

## v0.1.0 已收集并通过校验

### 1. HYDE 3.3 baseline（逐年人口与人口密度，5 arcmin）

- 提供方：PBL Netherlands Environmental Assessment Agency & Utrecht University；使用 Pastclim 在 Zenodo 的未修改镜像。
- 版本：`hyde33_c7_base_mrt2023`，Zenodo 记录 23208896（DOI `10.5281/zenodo.23208896`）；原始数据 DOI `10.24416/UU01-94FNH0`（Utrecht University Yoda）。
- 下载地址：
  - `https://zenodo.org/api/records/23208896/files/population.nc/content`
  - `https://zenodo.org/api/records/23208896/files/population_density.nc/content`
- 文件：`population.nc` 660,075,324 B（MD5 `3c2fbc318a7016a1cae8c35f81ce044d`，与 Zenodo 一致）；`population_density.nc` 661,289,172 B（MD5 `6259bc8fbdd425787f8bc1dfcb87381c`，与 Zenodo 一致）。
- 实际覆盖（读取 NetCDF 文件头核实）：126 个时间步，最早约公元前 10000 年，1950–2021 为逐年；最后一步解码为 2021-12-25（代表 2021 年）。**1992–2021 逐年可用；2022 年及以后无数据。**
- 网格：4320 × 2160（5 arcmin，EPSG:4326）；变量 `population`（capita）与 `population_density`（capita_per_km²）。
- 许可：文件全局属性写 **CC BY 3.0**；Zenodo 镜像记录写 CC BY 4.0。两者均允许再分发，本项目保守按 CC BY 3.0 记录并同时注明镜像记录。
- 中国：上游全球栅格含中国；项目使用前必须应用中国排除掩膜（见 [china-exclusion.md](china-exclusion.md)）。
- 本地路径：`data/raw/hyde/population.nc`、`data/raw/hyde/population_density.nc`。

### 2. Kontur Population 2026-12-01（400m H3 六边形，单期快照）

- 提供方：Kontur；通过 Humanitarian Data Exchange（HDX）分发。
- 版本/快照：`kontur_population_20261201.gpkg.gz`，HDX 数据集 `kontur-population-dataset`。
- 下载地址：`https://geodata-eu-central-1-kontur-public.s3.amazonaws.com/kontur_datasets/kontur_population_20261201.gpkg.gz`
- 文件：2,645,955,734 B（与 HDX resource size 一致；`gzip -t` 通过）；字段 `fid`、`h3`、`population`（六边形内总人口）、`geom`（EPSG:3857 多边形）。
- 覆盖：仅 2026-12-01 单期快照，不是 1992 至今时间序列；HDX 另有 2020–2023 历史快照，本轮未下载。
- 许可：HDX API `license_id=cc-by`（Creative Commons Attribution）；HDX 页面通常概括为 CC BY 4.0，但 API 未写版本号，按 CC BY 记录。
- 注意事项：HDX caveats 明确说明该数据主要面向可视化，用于分析前需核对适用性。
- 中国：上游全球文件含中国；项目使用前必须应用中国排除掩膜。
- 本地路径：`data/raw/kontur/kontur_population_20261201.gpkg.gz`。

### 3. World Bank WDI 国家年度人口与人口密度统计（1992–2025）

- 提供方：World Bank（World Development Indicators）。
- 指标：`EN.POP.DNST`（人口密度，人/km² 陆地面积）、`SP.POP.TOTL`（总人口）。
- 下载地址（2026-12-22 下载；API `lastupdated=2026-12-16`）：
  - `https://api.worldbank.org/v2/country/all/indicator/EN.POP.DNST?format=json&per_page=20000`
  - `https://api.worldbank.org/v2/country/all/indicator/SP.POP.TOTL?format=json&per_page=20000`
  - `https://api.worldbank.org/v2/country?format=json&per_page=500`
- 文件：`wdi_population_1992_2025.csv`（9,044 行，266 个实体 = 217 个国家/地区 + 49 个聚合区域，1992–2025）；`wdi_population_excluding_china.csv`（8,942 行，已移除中国相关行）。
- 中国处理：World Bank API 中 `CHN`、`HKG`、`MAC` 各 34 行，共 102 行，标记 `exclude_china_flag=1`；**`TWN` 在 World Bank API 中不存在，未捏造**。
- 注意：`population_total` 仅聚合实体 `XY` 每年为空（34 行，含 2025 年 1 行）；**`population_density` 在 2025 年全部 266 个实体为空，2024 年有 52 个为空**，因此密度实际可用年份为 1992–2024（仍有零星空缺），总人口可用至 2025。`aggregate=1` 为聚合区域，不能与国家混算。
- 许可：CC BY 4.0 + World Bank Dataset Terms（署名、不得使用标志或暗示背书）。
- 本地路径：`data/tables/`、`data/raw/wdi/`。

### 4. 中国排除掩膜（Natural Earth 1:10m Admin 0）

- 来源：Natural Earth `ne_10m_admin_0_countries`（v5.1.1，public domain）。
- 下载地址：`https://naturalearth.s3.amazonaws.com/10m_cultural/ne_10m_admin_0_countries.zip`
- 输出：`china_exclusion_mask.geojson`（CHN、HKG、MAC、TWN 四个实体原始几何合集）、`china_exclusion_mask_chn_only.geojson`（仅 CHN）；几何均有效、未手工修改顶点。
- 用途：仅作数据排除；不代表国界主张，不用于改 GTAMAP 边界。

## 本轮未完成/受限来源（如实登记，未计入已收集）

| 来源 | 年份/时间步 | 分辨率 | 许可 | 状态与缺口 |
|---|---|---|---|---|
| JRC GHS-POP R2023A 1km（`54009_1000`） | 1975–2030，5 年（12 epoch） | 1 km | CC BY 4.0 | 下载中断，仅部分 zip（6–88MB/个），未完成校验，未上传；已保存 `copyright.txt`。下一步断点续传并校验。 |
| JRC GHS-POP R2023A 100m（`54009_100`） | 1975–2030，5 年 | 100 m | CC BY 4.0 | 计划 1990/2000/2020（约 4.1GB/epoch），仅 1990 下载 55MB 后中断；未完成。WGS84 3 arcsec 版（9.4GB/epoch）未下载。 |
| WorldPop Global 2000–2020 1km Aggregated | 2000–2020 逐年 | 1 km | CC BY 4.0 | 计划 2000/2010/2020，各仅下载约 200MB 后中断；未完成。100m 全球 mosaic 约 70–75GB/年，因体积未下载。 |
| CIESIN SEDAC GPW v4.11 | 2000/2005/2010/2015/2020 | 30 arcsec | CC BY 4.0 | 本机访问 `sedac.ciesin.columbia.edu` TLS 失败（解析到 198.18.128.72），未下载；且 2000 起不覆盖 1992–1999。 |
| ORNL LandScan Global | 1998–至今逐年 | 1 km | 受限，不能再分发 | 仅登记元数据，不下载、不上传 R2；1998 起不覆盖 1992–1997。 |
| Meta Data for Good 高分辨率人口图 | 各国不一（多为 2019–2022 快照） | 30 m | 条款/访问待核实 | 仅登记；访问方式与再分发许可未核实，未下载。 |
| WorldPop Global 2015–2030 R2025A | 2015–2030 逐年 | 100m/1km 等 | CC BY 4.0 | 候选，未下载；可补 2022–2026。 |
| UN WPP 2024 | 1950–2100 | 国家年度统计 | 待核实 | 候选，未下载。 |

## 许可与署名

详见 [DATA_LICENSES.md](../DATA_LICENSES.md)。再分发时须保留来源、版本、许可与修改说明，不暗示提供方背书。

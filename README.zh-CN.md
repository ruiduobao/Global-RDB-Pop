# Global-RDB-Pop

[English](README.md)

全球人口与人口密度数据项目（1992 年至今，**中国除外**）。[Global-RDB-GDP](https://github.com/ruiduobao/Global-RDB-GDP) 的姊妹项目，为 `gtamap.org` 后续人口与 GDP 联合展示准备数据与元数据。

- 当前版本：**v0.2.0**（2026-12-22）；上一版 **v0.1.0** 保留在独立 R2 桶 `global-rdb-pop`（只读）。
- 数据窗口：**1992–至今**（各来源实际年份不同，见 [metadata/sources.csv](metadata/sources.csv) 与 [docs/coverage.md](docs/coverage.md)）。
- 空间范围：全球；**中国（CHN、HKG、MAC、TWN）不采用本项目全球产品**——锐多宝已有更好的中国人口数据，不得用全球产品覆盖或替代中国。
- 大文件位置：Cloudflare R2 新独立桶 **`global-rdb-pop-v0-2-0`**；GitHub 只放元数据、说明、脚本和小型统计表。
- 本轮未修改线上网站，未改 GTAMAP 显示的中国国界。

## v0.2.0 数据状态

**已收集并通过校验**
- **HYDE 3.3 baseline**（5 arcmin；**1992–2023 逐年**，v0.2.0 纠正 v0.1.0 误读的 1992–2021；2023 为数据发布时最后一年，可能为模型估计/外推）——人口与人口密度 NetCDF。
- **HYDE 中国排除派生层**（1992–2023）：逐年全球/中国/排除中国统计 CSV + 中国置 NoData（-9999）的密度 NetCDF。
- **WorldPop Global 2000–2020 1km Aggregated（unconstrained，DOI 10.5258/SOTON/WP00647）**：2000、2010、2020 三个基准年 GeoTIFF（1 km，43200×18720，float32，WGS84），字节数/TIFF 头/SHA-256 均通过校验。
- **WorldPop Global2 2015–2030 R2025A v1 1km constrained（alpha，DOI 10.5258/SOTON/WP00845）**：2021–2024 年度估计/投影（与 UN WPP 2024 对齐，不是人口普查实测）。
- **Kontur Population 2026-12-01**（400m H3 单期快照，CC BY）。
- **World Bank WDI** 国家年度总人口 1992–2025、人口密度 1992–2024（2025 密度全空；CHN/HKG/MAC 已标记/移除，TWN 源中无行、未捏造）。
- **Natural Earth 1:10m Admin 0 中国排除掩膜**（CHN/HKG/MAC/TWN，几何未修改）。

**缺口（如实记录，不捏造）**
- **JRC GHSL GHS-POP R2023A 1km/100m**：JRC 官方 FTP 当前停服（301→403 HTML 919 B，公告“temporarily unavailable until 4 January”），0/12 文件；2027-01-04 后重试。
- WorldPop 2000–2020 其余年份 2001–2019；WorldPop 100m 全球 mosaic（约 70–75GB/年）。
- CIESIN SEDAC GPW v4.11（SEDAC TLS 不可达）。
- ORNL LandScan（许可禁止再分发，仅元数据）。
- Meta Data for Good 30m（访问/条款未核实）；UN WPP 2024、Kontur 历史快照（元数据已核实，未下载）。

## 建议阅读

- [数据来源](docs/sources.md)、[DATA_LICENSES.md](DATA_LICENSES.md)、[纠错台账](metadata/correction_log.json)、[QA 报告](metadata/qa_report.json)
- [方法与单位](docs/methods.md)、[中国排除规则](docs/china-exclusion.md)
- [覆盖与缺口](docs/coverage.md)、[缺口与下一步](docs/gaps-and-next-steps.md)
- [R2 布局与新桶规则](docs/r2-layout.md)、[版本规则](docs/versioning.md)、[接入 gtamap.org 方案](docs/gtamap-integration.md)
- [收集清单](metadata/collection_manifest.json)、[sources.csv](metadata/sources.csv)、[coverage.csv](metadata/coverage.csv)、[R2 清单](metadata/r2_manifest.csv)、[HYDE 中国排除统计](metadata/hyde_excl_china_stats_1992_2023.csv)

## 许可

仓库代码目前不额外授予许可。各来源数据按各自许可使用与署名，见 [DATA_LICENSES.md](DATA_LICENSES.md)。本仓库不包含任何密钥或令牌。

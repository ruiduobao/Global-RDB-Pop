# Changelog

## v0.2.0 — 2026-12-22

- **新增 WorldPop Global 2000–2020 1km Aggregated**：2000/2010/2020 三个基准年全球 GeoTIFF，单流下载并通过字节数、TIFF 头、SHA-256 校验（CC BY 4.0）。
- **新增 WorldPop Global2 2015–2030 R2025A v1 1km constrained**：2021–2024 四个年份（alpha 公开版，年度估计/投影，与 UN WPP 2024 对齐，非普查实测）。
- **HYDE 3.3 时间轴纠错**：由标准日历误读的 1992–2021 更正为 **1992–2023 逐年**（`calendar='365_day'`，126 步，1950–2023 逐年；2023 可能为模型估计）；新增中国排除派生层（1992–2023 逐年统计 CSV 与密度 NetCDF，中国范围 -9999）。
- **GHSL GHS-POP 仍为缺口**：JRC 官方 FTP 停服（301→403，919 B HTML 公告“until 4 January”），0/12 文件；记录证据，2027-01-04 后重试。
- 登记/核实来源：WorldPop R2025A（目录/DOI/许可）、UN WPP 2024（CC BY 3.0 IGO，未下载）、Kontur 历史快照（HDX 元数据）；GPW v4.11 复测仍不可达。
- **修正 v0.1.0 文档错误**：v0.1.0 实际只收集 HYDE/Kontur/WDI/掩膜，未收集 GHSL/WorldPop（旧 CHANGELOG/versioning 误称已收集）；修正 WDI 中国标记仅 CHN/HKG/MAC（TWN 无行）；修正覆盖表缺 Natural Earth 行；补充 `storage_mode`/`parts_manifest_key` 以反映 R2 分片存储。
- **R2 新桶**：v0.2.0 发布到新建独立桶 `global-rdb-pop-v0-2-0`；旧桶 `global-rdb-pop`（v0.1.0，55 对象 + CURRENT.json）只读保留，未覆盖/删除任何旧对象。
- 写入统一纠错台账 `metadata/correction_log.json`（16 条）与更新 QA 报告。

## v0.1.0 — 2026-12-22

- 建立 `Global-RDB-Pop` 本地项目与 GitHub 仓库（`ruiduobao/Global-RDB-Pop`）。
- 创建 Cloudflare R2 桶 `global-rdb-pop` 并上传 v0.1.0 数据（55 对象 + `CURRENT.json`）。
- 实际收集并通过校验：HYDE 3.3 baseline（5 arcmin；现更正为 1992–2023 逐年）、Kontur Population 2026-12-01（400m H3）、World Bank WDI 国家年度人口/密度（1992–2025 总人口、1992–2024 密度；CHN/HKG/MAC 标记/移除，TWN 源中无行）、Natural Earth 中国排除掩膜。
- **未收集 GHSL 1km/100m 与 WorldPop**（仅尝试下载，部分文件不完整，未计入清单；GHSL copyright.txt 作为许可证据保留）。v0.1.0 旧发布说明曾误称已收集 GHSL/WorldPop，已在 v0.2.0 更正。
- 写入 gtamap.org 后续接入方案；v0.1.0 未改线上网站、未改 GTAMAP 中国国界。

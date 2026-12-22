# Changelog

## v0.1.0 — 2026-12-22

- 建立 `Global-RDB-Pop` 本地项目与 GitHub 仓库（`ruiduobao/Global-RDB-Pop`）。
- 创建 Cloudflare R2 桶 `global-rdb-pop` 并上传本版本收集的数据。
- 收集/登记来源：GHSL GHS-POP R2023A（1km 1975–2030 全 12 epoch；100m 1990/2000/2020）、WorldPop 1km（2000/2010/2020）、HYDE 3.3（逐年 population / population_density，镜像）、Kontur Population 2026-12-01（400m H3）、World Bank WDI 国家年度人口/密度 1992–2025；登记 GPW v4.11、LandScan、Meta 高分辨率人口图等待核实/受限来源。
- 建立中国排除掩膜（CHN/HKG/MAC/TWN）与说明；原始全球文件保留为来源档案，不用于覆盖中国。
- 写入 gtamap.org 后续接入方案；本轮未改线上网站、未改 GTAMAP 中国国界。

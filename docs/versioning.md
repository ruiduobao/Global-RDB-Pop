# 版本规则 / Versioning

版本号采用 `vMAJOR.MINOR.PATCH`：

- **MAJOR**：数据模型或目录结构不兼容变更（例如更换主栅格网格、改变核心字段语义、移除已有来源）。
- **MINOR**：新增来源、新增年份/分辨率、新增派生图层或大版本数据刷新（每次“大版本”至少递增 MINOR）。
- **PATCH**：文档、脚本修复、元数据更正，不改变数据内容。

## 每个大版本必须同步的三处

1. **GitHub**（`ruiduobao/Global-RDB-Pop`）
   - 更新 `metadata/sources.csv`、`metadata/collection_manifest.json`、`metadata/coverage.csv`、`metadata/r2_manifest.csv`、`metadata/correction_log.json`、`CHANGELOG.md`。
   - 打标签 `vX.Y.Z`，并在 GitHub Releases 发布说明（附件只放小型元数据/校验清单，不放巨型栅格）。
2. **Cloudflare R2 —— 每个版本使用新建的独立存储桶**
   - 历史桶 `global-rdb-pop` 保存 `v0.1.0`，**只读保留，绝不覆盖、删除或清空其中对象/CURRENT.json**。
   - `v0.2.0` 使用新建独立桶 **`global-rdb-pop-v0-2-0`**（前缀 `v0.2.0/`，根 `CURRENT.json` 指向本版本）。
   - 以后每个大版本同样新建独立桶（建议 `global-rdb-pop-vX.Y.Z`），把该版本完整数据写入新桶；旧桶/旧对象永久保留用于回滚和审计。
   - 上传后回读校验字节数与 SHA-256（分片文件用 `scripts/r2_sync.py reassemble` 抽验），写入 `metadata/r2_manifest.csv`；不删除旧版本。
3. **gtamap.org**
   - 在 GTAMAP 的发布流程中更新人口图层清单与瓦片/COG 路径（通过独立 PR，人工审核后部署）。
   - 通过 `CURRENT.json` 或明确的版本桶引用读取当前版本，不直接覆盖旧对象。
   - 中国区域继续使用 GTAMAP 既有中国边界与锐多宝中国人口数据，不加载本项目的中国像元；不修改 GTAMAP 中国国界。
   - 更新后验证：版本号、校验和、中国范围被排除、页面无报错。

## 版本记录

| 版本 | 日期 | R2 桶 | 摘要 |
|---|---|---|---|
| v0.1.0 | 2026-12-22 | `global-rdb-pop`（只读保留） | 初始版本：HYDE 3.3（5 arcmin，1992–2023；v0.1.0 报告曾误记为 1992–2021，v0.2.0 已纠错）、Kontur 2026-12-01（400m H3）、World Bank WDI 1992–2025 总人口 / 1992–2024 密度（CHN/HKG/MAC 已排除，TWN 无行不捏造）、中国排除掩膜。**GHSL 与 WorldPop 在 v0.1.0 仅尝试下载、未入清单**（v0.1.0 CHANGELOG/versioning 曾误称已收集，v0.2.0 已更正）。 |
| v0.2.0 | 2026-12-22 | `global-rdb-pop-v0-2-0`（新建） | 补 WorldPop 2000–2020 1km（2000/2010/2020）、WorldPop R2025A 1km（2021–2024，估计/投影）；HYDE 时间轴纠错为 1992–2023 并新增中国排除派生统计与密度 NetCDF；登记 WorldPop R2025A、UN WPP 2024、Kontur 历史快照元数据；GHSL 因 JRC 官方 FTP 停服（至 2027-01-04）记为缺口；修正 v0.1.0 发布说明错误、R2 分片元数据、版本桶规则与文档一致性。 |

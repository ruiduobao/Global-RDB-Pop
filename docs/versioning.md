# 版本规则 / Versioning

版本号采用 `vMAJOR.MINOR.PATCH`：

- **MAJOR**：数据模型或目录结构不兼容变更（例如更换主栅格网格、改变核心字段语义、移除已有来源）。
- **MINOR**：新增来源、新增年份/分辨率、新增派生图层或大版本数据刷新（每次“大版本”至少递增 MINOR）。
- **PATCH**：文档、脚本修复、元数据更正，不改变数据内容。

## 每个大版本必须同步的三处

1. **GitHub**（`ruiduobao/Global-RDB-Pop`）
   - 更新 `metadata/sources.csv`、`metadata/collection_manifest.json`、`metadata/coverage.csv`、`metadata/r2_manifest.csv`、`CHANGELOG.md`。
   - 打标签 `vX.Y.Z`，并在 GitHub Releases 发布说明（附件只放小型元数据/校验清单，不放巨型栅格）。
2. **Cloudflare R2**（桶 `global-rdb-pop`）
   - 新版本数据写入 `vX.Y.Z/...` 前缀，或按 `datasets/<source>/<version>/...` 写入并在根 `CURRENT.json` 指向当前版本。
   - 上传后回读校验字节数与 SHA-256，写入 `metadata/r2_manifest.csv`。
   - 不删除旧版本；回滚通过把 `CURRENT.json` 指回旧版本完成。
3. **gtamap.org**
   - 在 GTAMAP 的发布流程中更新人口图层清单与瓦片/COG 路径（通过独立 PR，人工审核后部署）。
   - 中国区域继续使用 GTAMAP 既有中国边界与锐多宝中国人口数据，不加载本项目的中国像元；不修改 GTAMAP 中国国界。
   - 更新后验证：版本号、校验和、中国范围被排除、页面无报错。

## 版本记录

| 版本 | 日期 | 摘要 |
|---|---|---|
| v0.1.0 | 2026-12-22 | 初始版本：建立本地项目、GitHub 仓库、R2 桶；收集 GHSL GHS-POP（1km 全时段、100m 关键年份）、WorldPop 1km 基准年、HYDE 3.3 逐年、Kontur 2026 快照、World Bank WDI 国家年度统计；建立中国排除掩膜与 gtamap.org 接入方案。 |

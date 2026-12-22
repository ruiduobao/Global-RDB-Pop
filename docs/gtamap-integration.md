# 接入 gtamap.org 方案（后续，不在本轮实施）

本轮**未修改** `/workspace/gtamap-20261222`、未改线上 `gtamap.org` / `gtamapdata.org`、未部署、未改中国国界。以下为只读调研后的后续方案草稿。

## 1. GTAMAP 现状（只读核实）

- GTAMAP 是 Cloudflare Pages 静态站点 + Pages Functions（`functions/`、`cloudflare/community/`）+ D1（社区编辑）+ 公共静态数据域 `data.gtamapdata.org`；仓库 README 与 `openapi.json` 描述站点、API 与发布契约。
- 地图以 EPSG:8857 Equal Earth 瓦片（`assets/data/equal-earth/v1/index.json`）和按需加载的 WGS84 行政区几何呈现；国家/地区用 `(scope, iso3, level, snapshot_year, unit_id)` 作为连接键。
- CHN 与 TWN 在社区编辑器中只读；项目明确要求保持中国国界不变。人口图层接入时不得修改任何边界数据或显示样式。

## 2. 人口数据组织建议

R2 桶（每个版本独立桶，旧桶只读保留）：v0.1.0 在 `global-rdb-pop`；v0.2.0 在 `global-rdb-pop-v0-2-0`。建议按版本与用途分层：

```
v0.2.0/
  upstream/...                 # 原始归档（含中国像元；不直接对外）
  derived/pop/
    ghsl_1km/YYYY/*.tif        # 中国已置 NoData 的 COG（EPSG:54009）
    ghsl_100m/YYYY/*.tif
    worldpop_1km/YYYY/*.tif    # 中国已置 NoData
    hyde_5min/YYYY/*.tif       # 中国已置 NoData
    kontur/2026-12-01/*.pmtiles# 中国已排除的 H3 聚合
  tiles/                       # 供网页使用的 MVT/PMTiles（EPSG:8857 或 3857）
  tables/wdi_population_excluding_china.csv
  metadata/manifest.json
CURRENT.json                   # 当前版本指针
```

- 通过独立域名（例如 `pop-data.gtamap.org`）或 Worker 暴露 `derived/` 与 `tiles/`；`upstream/` 保持私有，避免把含中国的原始全球产品直接公开给网站。
- 网页只加载 `derived/` 与 `tiles/`；中国范围在生成阶段已置 NoData，并在 UI 图例标注“中国另有更好数据，本图层不覆盖中国”。中国区域继续使用锐多宝中国人口数据与 GTAMAP 既有中国边界。
- 时间轴：以年份为键；HYDE 1950–2021 逐年；GHSL 1975–2030 五年；WorldPop 2000–2020 逐年；Kontur 单期快照。预测年份（GHSL 2025/2030、WorldPop 2025–2030）在 UI 明确标注“投影/估计”，不得显示为实测。
- 与 GDP 联合：按 `(iso3, year)` 关联国家级统计；栅格与行政区叠加时按 `(scope, iso3, level, snapshot_year, unit_id)` 做分区统计（zonal statistics），不要用 `unit_id` 单独连接（GTAMAP 文档指出 FRA 存在跨层级重复 ID）。

## 3. 每个大版本的同步流程

1. **本地构建与 QA**：更新 `metadata/sources.csv`、`collection_manifest.json`、`coverage.csv`、`r2_manifest.csv`；运行 `scripts/qa_check.py` 与 `scripts/verify_manifest.py`；生成中国排除后的派生 COG/瓦片；记录纠错日志。
2. **GitHub**：提交到 `ruiduobao/Global-RDB-Pop`，打标签 `vX.Y.Z`，创建 GitHub Release（说明 + 小型 manifest/checksums 附件）；不把大栅格或密钥放入 Git。
3. **Cloudflare R2**：每个新版本新建独立桶（例如 `global-rdb-pop-vX.Y.Z`），用 `python3 scripts/r2_sync.py --bucket global-rdb-pop-vX.Y.Z upload --prefix vX.Y.Z/...` 上传该版本完整派生数据与元数据；回读校验；旧桶与旧对象永久保留、绝不覆盖/删除（回滚只需将网站清单指向旧版本桶）。
4. **gtamap.org**：在 GTAMAP 仓库新分支更新人口图层清单/前端入口（只引用新版本 `CURRENT.json` 指向的 `derived/`），提交 PR 并人工审核后由 GTAMAP 维护者部署；部署前验证中国范围无数据、中国国界几何未变、缓存版本号更新；回滚时把 `CURRENT.json` 指回旧版本。
5. **通知/文档**：更新 `CHANGELOG.md` 与网站说明；保留每源许可与署名。

## 4. 本轮边界

- 未改 GTAMAP 任何文件、未部署、未改线上站点、未改中国国界、未公开 R2 桶。
- 以上接入方案留待后续单独任务实施。

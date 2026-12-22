# 中国排除规则 / China exclusion

## 规则

- **中国另有更好的数据**：锐多宝已有更好的中国人口数据。本项目的全球人口产品**不用于覆盖、替代或展示中国范围**。
- 本仓库定义排除集合为 ISO3：**CHN、HKG、MAC、TWN**（分别提供全集与仅 CHN 的掩膜，便于按需使用）。该集合只用于数据排除，不代表项目对国界的任何主张，也不得用于修改 GTAMAP 显示的中国国界。
- 排除掩膜直接使用 **Natural Earth 1:10m Admin 0 Countries**（public domain）的原始几何，不手工改动任何边界顶点。掩膜文件位于：
  - `metadata/china_exclusion_mask.geojson`（CHN + HKG + MAC + TWN）
  - `metadata/china_exclusion_mask_chn_only.geojson`（仅 CHN）
- 上游全球栅格（GHSL、WorldPop、HYDE、Kontur 等）原始文件含中国像元，保留为来源档案并明确标记 `china_in_upstream=1`。**任何对外服务层、网站瓦片、派生统计与发布表都必须先应用排除掩膜**，中国范围内像元置为 NoData，并在图例/说明中注明“中国另有更好数据，本图层不覆盖中国”。
- 国家年度统计表保留全部行用于审计，并用 `exclude_china_flag=1` 标记 World Bank WDI 中实际存在的 CHN/HKG/MAC（各 34 行，共 102 行）；`TWN` 不在 World Bank API/CSV 中（0 行），未捏造；对外使用的 `wdi_population_excluding_china.csv` 已移除这些标记行。

## 原因

不是中国没有人口数据，而是本项目使用的全球产品（100m–10km 栅格）在中国范围内的精度、更新频率和行政区适配均不如锐多宝已有的中国人口数据。用较差的全球产品覆盖中国会降低中国区域质量，因此明确排除。

## 不改中国国界

- 本项目不修改 `/workspace/gtamap-20261222`、GTAMAP 仓库或线上网站中的任何边界几何、坐标、显示样式或边界数据。
- 排除掩膜仅作为数据处理输入；其几何与 Natural Earth 原始文件逐字节/逐坐标一致。
- 若未来 gtamap.org 接入本数据，中国区域的边界与显示继续沿用 GTAMAP 既有中国国界，不得因人口图层而改变。

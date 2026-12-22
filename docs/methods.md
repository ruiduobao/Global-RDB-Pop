# 方法与单位 / Methods

## 产品类型

| 类型 | 含义 | 处理方式 |
|---|---|---|
| 人口数栅格（population count） | 每个像元内常住人口数（人） | 密度（人/km²）= 人口数 ÷ 像元面积（km²）；GHSL/WorldPop/Kontur 属于此类 |
| 人口密度栅格（population density） | 每像元人口密度（人/km² 或人/格） | 直接使用，核对元数据单位 |
| 国家年度统计 | 国家/地区年度总人口与人口密度 | 表格直接使用，按 ISO3 + year 关联 |

## 坐标系与像元面积

- **GHSL GHS-POP R2023A**：Mollweide 等积投影（EPSG:54009）。100m 与 1km 产品像元面积固定（约 0.01 km² / 1 km²），可直接换算密度。
- **WorldPop 2000–2020 1km（unconstrained）**：WGS84 经纬度（EPSG:4326），43200×18720，float32；像元面积随纬度变化，计算密度需用球面像元面积。
- **WorldPop R2025A v1 1km constrained**：WGS84（EPSG:4326），alpha 公开版，年度估计/投影（与 UN WPP 2024 对齐），不是普查实测；与 Global_2000_2020 属不同版本，不得无说明混用。
- **HYDE 3.3**：地理经纬度网格（约 5 arcmin），密度字段以数据自带 `population_density` 为准；使用前以 NetCDF 元数据核实单位。
- **Kontur**：H3 六边形（400m 级），字段为六边形人口数；密度需除以六边形面积。

## 中国排除

所有对外层应用 `metadata/china_exclusion_mask.geojson` 掩膜；中国范围置 NoData，不参与统计与展示。原始上游全球文件保留为来源档案，不代表项目采用其中国部分。

## 统计表口径

- World Bank WDI `EN.POP.DNST`：人口密度（人/km² 陆地面积）；`SP.POP.TOTL`：总人口。保留 World Bank 原始 `countryiso3code`，用国家元数据区分国家与聚合区域。
- 中国及相关经济体（CHN、HKG、MAC）保留审计行并标记 `exclude_china_flag=1`（各 34 行，共 102 行）；`TWN` 不在 World Bank WDI API/CSV 中（0 行），未捏造。对外 CSV 已移除标注行。

## 禁止事项

- 不得跨来源直接相加或平均人口栅格（定义、年份、分辨率、方法不同）。
- 不得用全球产品覆盖中国，不得修改 GTAMAP 中国国界。
- 不得把预测年份（如 GHSL 2025/2030、WorldPop 2025–2030）当作实测人口。

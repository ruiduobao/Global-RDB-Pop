# 数据许可与署名 / Data licences and attribution

本文件汇总本项目各来源的权利状态，不构成对仓库代码的许可，也不替代各提供方的正式条款。**仓库代码目前不额外授予许可。** 每个来源的版本、URL、年份、分辨率和缺口见 [docs/sources.md](docs/sources.md) 与 [metadata/sources.csv](metadata/sources.csv)。

| 来源 | 记录状态 | 条件与官方条款 |
|---|---|---|
| JRC GHSL GHS-POP R2023A（GHS_POP_GLOBE_R2023A） | CC BY 4.0 | © European Union, 1995–2026；允许复用，须适当署名并标明修改。官方版权文件随数据保存。`https://human-settlement.emergency.copernicus.eu/`；`https://creativecommons.org/licenses/by/4.0/` |
| WorldPop Global 2000–2020（1km Aggregated） | CC BY 4.0（WorldPop FAQ 核实） | 须署名 WorldPop / University of Southampton 及原始数据提供方，标明修改，不暗示背书。`https://www.worldpop.org/`；`https://creativecommons.org/licenses/by/4.0/` |
| WorldPop Global2 2015–2030 R2025A v1（1km constrained） | CC BY 4.0；DOI `10.5258/SOTON/WP00845` | alpha 公开版，年度估计/投影（与 UN WPP 2024 对齐），不是普查实测；须署名并标明产品版本与估计/投影性质。`https://creativecommons.org/licenses/by/4.0/` |
| HYDE 3.3 baseline（Zenodo 镜像 23208896） | CC BY 3.0（NetCDF 文件属性）/ Zenodo 记录 CC BY 4.0 | 文件全局属性标注 CC BY 3.0，Zenodo 镜像记录标注 CC BY 4.0；两者均允许再分发，本项目保守按 CC BY 3.0 记录并同时注明。覆盖 10000 BCE–2023（1950–2023 逐年；2023 可能为模型估计）；原始 HYDE 3.3 由 PBL/Utrecht University 发布（DOI `10.24416/UU01-94FNH0`），须引用 HYDE 3.3 并注明使用未修改镜像。`https://zenodo.org/records/23208896` |
| HYDE 中国排除派生层（1992–2023 统计与密度 NetCDF） | HYDE CC BY 3.0/4.0 + Natural Earth public domain | 本项目派生，须注明修改：按 Natural Earth 未修改几何（CHN/HKG/MAC/TWN）将中国范围置为 -9999 NoData；掩膜不代表国界主张。 |
| Kontur Population（2026-12-01 快照） | CC BY（HDX `license_id=cc-by`；未写版本号） | HDX API 标注 CC BY（常见概括为 CC BY 4.0，但 API 未写版本号）；须署名 Kontur / Humanitarian Data Exchange，标明修改，不暗示背书；HDX caveats 说明该数据主要用于可视化。`https://data.humdata.org/dataset/kontur-population-dataset` |
| World Bank WDI（EN.POP.DNST、SP.POP.TOTL） | CC BY 4.0（World Bank Dataset Terms 另含强制附加条款） | 须署名 The World Bank 及原始提供方，附条款链接，不使用 World Bank 标志，不暗示背书。总人口 1992–2025、人口密度 1992–2024 可用（2025 密度全空）。`https://www.worldbank.org/ext/en/legal/terms-conditions/datasets`；`https://datacatalog.worldbank.org/public-licenses` |
| CIESIN SEDAC GPW v4.11 | CC BY 4.0（待下载核实） | 本轮因网络不可达未下载，仅登记元数据；如后续获取，须署名 CIESIN/Columbia University 与 SEDAC。`https://sedac.ciesin.columbia.edu/data/collection/gpw-v4` |
| LandScan Global（ORNL） | 不可再分发（需许可） | 仅登记元数据，不下载、不存入公开 R2，不用于再分发。`https://landscan.ornl.gov/` |
| UN World Population Prospects 2024（WPP 2024） | CC BY 3.0 IGO（官方 downloads.json 页脚核实；未下载） | 若采用须署名 United Nations Population Division (2024) *World Population Prospects 2024, Online Edition* 并区分估计与投影年份。`https://population.un.org/wpp/` |
| Meta Data for Good High Resolution Population Density Maps | 待核实/访问受限 | 本轮仅登记，不下载、不再分发；使用前须核对 Meta 条款。`https://dataforgood.facebook.com/dfg/tools/high-resolution-population-density-maps` |
| Natural Earth 1:10m Admin 0 Countries（中国排除掩膜） | Public domain | 不要求署名，但建议注明 Natural Earth；不手工修改边界几何。`https://www.naturalearthdata.com/about/terms-of-use/` |

## 修改与再分发说明

- 本项目对上游数据可能进行格式转换、分片归档、按中国排除掩膜裁剪、生成统计表或 COG 等修改；再分发时须注明修改。
- 上游全球文件含中国像元，仅作来源档案；对外发布层必须应用中国排除掩膜。
- 不得使用任何提供方标志或暗示其对本项目的背书。

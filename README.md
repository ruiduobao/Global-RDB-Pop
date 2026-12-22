# Global-RDB-Pop

全球人口与人口密度数据项目（1992 年至今，中国除外）。本仓库是 [Global-RDB-GDP](https://github.com/ruiduobao/Global-RDB-GDP) 的姊妹项目，面向 `gtamap.org` 后续的人口与 GDP 联合展示。

- 当前版本：**v0.1.0**（2026-12-22）
- 数据窗口：**1992–至今**（不同来源实际年份不同，详见 [metadata/sources.csv](metadata/sources.csv) 与 [docs/coverage.md](docs/coverage.md)）
- 空间范围：全球；**中国（CHN、HKG、MAC、TWN）不采用本项目的全球产品**，原因：锐多宝已有更好的中国人口数据，不用较差的全球产品覆盖或替代中国。
- 大文件位置：Cloudflare R2 桶 `global-rdb-pop`（原始栅格与归档）；GitHub 只放元数据、说明、脚本和小型统计表。
- 本轮未修改线上网站，未改 GTAMAP 显示的中国国界。

## 重要说明

1. 上游全球人口栅格（GHSL、WorldPop、HYDE、Kontur 等）在原始文件中包含中国。本仓库把它们作为来源档案记录；项目的数据使用与后续发布层必须应用 [docs/china-exclusion.md](docs/china-exclusion.md) 的排除掩膜，不得用全球产品覆盖中国。
2. 人口栅格多为**人口数（population count）**而非密度。密度可由人口数 ÷ 像元面积得到；HYDE 同时提供 `population_density`。字段和单位见 [docs/methods.md](docs/methods.md)。
3. 1992–1999 年没有公开可再分发的 100m/1km 逐年全球人口栅格；该时段最细的公开可再分发产品是 GHSL GHS-POP 的 1990/1995 五年 epoch（100m/1km）和 HYDE 3.3 的逐年约 5 arcmin 栅格。完整缺口见 [docs/gaps-and-next-steps.md](docs/gaps-and-next-steps.md)。
4. LandScan 因许可不允许再分发，只登记元数据，不下载、不上传。

## 快速入口

- [中文说明](README.zh-CN.md)
- [数据来源与许可](docs/sources.md)、[DATA_LICENSES.md](DATA_LICENSES.md)
- [方法与单位](docs/methods.md)
- [中国排除规则](docs/china-exclusion.md)
- [覆盖与缺口](docs/coverage.md)、[缺口与下一步](docs/gaps-and-next-steps.md)
- [R2 存储布局与同步](docs/r2-layout.md)
- [版本规则](docs/versioning.md)
- [接入 gtamap.org 方案](docs/gtamap-integration.md)
- [机器可读来源表](metadata/sources.csv)、[收集清单](metadata/collection_manifest.json)、[R2 对象清单](metadata/r2_manifest.csv)、[国家年度统计](metadata/wdi_population_1992_2025.csv)

## 许可

仓库代码目前不额外授予许可。各来源数据按各自许可使用与署名，见 [DATA_LICENSES.md](DATA_LICENSES.md)。本仓库不包含任何密钥或令牌。

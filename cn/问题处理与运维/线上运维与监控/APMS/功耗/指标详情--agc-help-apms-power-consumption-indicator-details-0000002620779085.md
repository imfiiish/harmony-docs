---
title: "指标详情"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-monitoring/agc-help-apms-power-consumption-indicator-details-0000002620779085
fileName: agc-help-apms-power-consumption-indicator-details-0000002620779085
lang: cn
section: "问题处理与运维 > 线上运维与监控 > APMS > 功耗"
updated: "2026-10-09 13:46:56"
---
# 指标详情

终端用户使用鸿蒙应用的过程中，可能出现应用功耗的问题，这些问题会上报并呈现到功耗的指标详情页面。开发者可以在该页面查看应用器件耗电趋势、耗电速率与维度分布。

1. 登录HarmonyOS 开发者中心，点击“应用管理”。
2. 在左上角的应用列表中选择对应应用/元服务。
3. 左侧导航栏选择“质量和运维 > APMS >故障指标”，进入故障指标主界面。
4. 选择“功耗”页签，进入功耗指标详情页面。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c2/v3/ceqO42TfRHOLTf-haRMKnQ/zh-cn_image_0000002719090484.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=0FBCB5E23C27013C5DEC76F55CF7979B19B0055BAF04BDB88F98B6643A5221C8)
  以下为功耗指标图表对应的筛选条件说明：
  | 筛选条件 | 说明 |
  | --- | --- |
  | 应用版本 | 应用的版本号 |
  | 系统版本 | 应用运行的系统版本 |
  | 设备型号 | 设备型号代码，例如：“ALN-AL00”对应“Mate 60 Pro” |
  | 时间范围 | 筛选数据的时间段 |

#### 趋势分析

功耗趋势分析呈现应用功耗数据的变化情况。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/82/v3/Fp3FArNyRAaSgoZE1LpnUQ/zh-cn_image_0000002748530389.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=87A9FBA22BC13EBAB6386888EAF024B58CE69509478C07F4353C6C7E2442F148)

- 耗电趋势图表默认呈现前台耗电量关于版本的柱形趋势图，每个柱形内通过不同颜色呈现不同器件的耗电量。
- 左上角下拉筛选可以切换耗电趋势的指标计算方式，支持“前台”、“后台”。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c4/v3/2uLfQYdkSNa2m-V1HM2NGw/zh-cn_image_0000002748610467.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=1F428DE655AE224034F390E829790D1510FC2917442CB991C882BB29A6F5F590)

- 左图展示前台耗电速率与后台耗电速率随时间的变化趋势；右图展示前台使用时长、后台使用时长、总使用时长随时间的变化趋势。
- 左上角（右图-使用时长）下拉筛选可以切换使用时长趋势图标指标的计算方式，支持“分钟”、“小时”。

#### 维度分布

应用功耗维度分布呈现应用功耗数据与应用版本等维度的集中分布关系。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c7/v3/BvnJmWKjQ1GIlavYTUh5ag/zh-cn_image_0000002718930570.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=5029E7DDFD0B32B624F01E94E026D6EA2D525BADA512EBE503D2AB8B63FC926A)

- 维度分布图表默认展示“前台耗电量”在“应用版本”、“系统版本”、“设备型号”三个维度上的Top 5分布情况，展示对应维度值的占比。
- 切换右上角下拉筛选可以更新维度分布的计算依据，支持“前台耗电量”、 “后台耗电量”、 “前台耗电速率”与 “后台耗电速率”。

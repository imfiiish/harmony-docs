---
title: "指标详情"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-monitoring/agc-help-apms-lag-indicator-details-0000002620717723
fileName: agc-help-apms-lag-indicator-details-0000002620717723
lang: cn
section: "问题处理与运维 > 线上运维与监控 > APMS > 卡顿"
updated: "2026-10-09 13:46:55"
---
# 指标详情

终端用户使用鸿蒙应用的过程中，可能出现滑动丢帧的卡顿问题，这些问题会上报并呈现到卡顿指标详情页面。开发者可以在该页面查看丢帧趋势、丢帧分布与TOP问题页面。

1. 登录HarmonyOS 开发者中心，点击“应用管理”。
2. 在左上角的应用列表中选择对应应用/元服务。
3. 左侧导航栏选择“质量和运维 > APMS >故障指标”，进入故障指标主界面。
4. 选择“卡顿”页签，进入卡顿指标主页面。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8a/v3/JClCsihsSLiDZVtuBNN2IA/zh-cn_image_0000002748609325.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=569BBA56786CA2EA72DB22B0D4C720E60688D0043A890371D3CF49CDE65706DB)
  以下为卡顿指标图表对应的筛选条件说明：
  | 筛选条件 | 说明 |
  | --- | --- |
  | 应用版本 | 应用的版本号 |
  | 系统版本 | 应用运行的系统版本 |
  | 设备型号 | 设备型号代码，例如：“ALN-AL00”对应“Mate 60 Pro” |
  | 时间范围 | 筛选数据的时间段，支持以下数据聚合粒度： 天：最长跨度30天，时间支持按天调整小时：最长跨度7天，时间支持按小时调整 |

#### 丢帧趋势

丢帧趋势呈现滑动丢帧数据随时间的变化情况。

丢帧趋势展示每小时丢帧数趋势（左图）与卡顿影响设备数趋势（右图）。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a2/v3/fRHpOzp6TuSDzNbInmBuSQ/zh-cn_image_0000002748529245.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=8E947F79F9EE01EE5A86210CEAC935C51ABD583929173756DAF4CF89AA99C026)

每小时丢帧数：滑动过程丢帧数量 / 滑动时长。卡顿影响设备数：滑动过程中最大应用单帧耗时 > 33ms的设备数量。

#### 维度分布

卡顿维度分布呈现卡顿数据与应用版本等维度的集中分布关系。

维度分布图表默认展示卡顿影响设备数在“应用版本”、“系统版本”、“设备型号”三个维度上的TOP5分布情况，展示对应维度值的占比。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/42/v3/tb5LUq0RR42SBLzuJrCSrQ/zh-cn_image_0000002748529241.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=8974BC8853D231C19CED6A783CE0940EFF120B7AE9F8DA52300D402C411AE559)

#### TOP问题页面

TOP问题页面是呈现卡顿问题出现频率最高的页面集合。

点击操作栏的“查看”，可以跳转“问题页面详情”，查看指定问题页面的卡顿情况。

问题页面是基于Ability名称、页面URL、页面名称三者标识。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c0/v3/xF5GMxqkQUugAD25_6Jncg/zh-cn_image_0000002719089340.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=9BB6840ABDA5DD94ADB7B8B3D58DC2245C463E0D379050C63DED316891544228)

|  |  |
| --- | --- |
| **参数** | **说明** |
| Ability名称 | Ability组件的名称 |
| 页面URL | 标识页面位置的唯一路径字符串 |
| 页面名称 | 页面本身的标识符，通常是页面文件的名称 |
| 每小时丢帧数 | 此页面每小时丢帧数量情况 |
| 卡顿影响设备数 | 此页面发生卡顿所影响的设备总数 |

#### 问题页面详情

问题页面详情主要呈现某个问题页面的“丢帧趋势”与“维度分布”。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/aa/v3/JYL-dRGvTB-vWrV8l3sqMQ/zh-cn_image_0000002718929414.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=268DAF457458D9352BA6C314B7AC4567005A4B606F5E0D9EB4B7AEBBEAED256C)

该页面呈现的“丢帧趋势”、“维度分布”与卡顿指标主页面相同。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a2/v3/iSM3qiUFQ1y6IdjHpc3zhA/zh-cn_image_0000002718929426.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=B77F46809650296A66589140B00E0C271B803414B7D05019EFF9BFAF7654DB94)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/51/v3/SyBkRNutTFGd3eM8A48oPA/zh-cn_image_0000002748609317.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=AC0FC25693E79888E29A3B009D7BD1B626D3FFD59DB16C8AAB26FD2073AE2684)

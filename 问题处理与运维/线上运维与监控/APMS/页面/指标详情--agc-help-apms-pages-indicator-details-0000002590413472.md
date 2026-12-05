---
title: "指标详情"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-monitoring/agc-help-apms-pages-indicator-details-0000002590413472
fileName: agc-help-apms-pages-indicator-details-0000002590413472
lang: cn
section: "问题处理与运维 > 线上运维与监控 > APMS > 页面"
updated: "2026-10-09 13:46:56"
---
# 指标详情

终端用户使用鸿蒙应用的过程中，可能出现应用页面切换慢的问题，这些问题会上报并呈现到页面切换的指标详情页面。开发者可以在该页面查看页面切换趋势、页面切换分布与TOP问题页面。

1. 登录HarmonyOS 开发者中心，点击“应用管理”。
2. 在左上角的应用列表中选择对应应用/元服务。
3. 左侧导航栏选择“质量和运维 > APMS >故障指标”，进入故障指标主界面。
4. 选择“页面”页签，点击“Ability页面切换”，进入页面切换指标主页面。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/71/v3/HA_Vt_0wSU2I1sodpANk0A/zh-cn_image_0000002748610003.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=6F92ED2A3EE513F9173ECF517D2478D36909C6A5EE1C663D014C3CB49215E09E)以下为页面指标图表对应的筛选条件说明：
  | 筛选条件 | 说明 |
  | --- | --- |
  | 应用版本 | 应用的版本号 |
  | 系统版本 | 应用运行的系统版本 |
  | 设备型号 | 设备型号代码，例如：“ALN-AL00”对应“Mate 60 Pro” |
  | 慢切换阈值 | 超过阈值的页面切换视为慢切换 |
  | 时间范围 | 筛选数据的时间段，支持以下数据聚合粒度： 天：最长跨度30天，时间支持按天调整小时：最长跨度7天，时间支持按小时调整 |
5. 点击“慢切换阈值”右侧的齿轮，可以为当前选中的设备型号（如未选择则是全部设备型号）配置“慢切换”阈值。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/88/v3/Txg1Ri6gTB6qQbim_iyUSA/zh-cn_image_0000002748529925.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=1554C75F977342064D85D0A70185EC004E957FD3413C652D0B51F3574B5EFB47)

#### 趋势分析

页面切换趋势分析呈现页面切换数据随时间的变化情况。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f5/v3/OeNB2VzlQL-Bc3UmrKXqFQ/zh-cn_image_0000002718930104.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=73726C91FB9773D925E127CE8B98443AAE85F9154640AFFDF6DF7727A66962C5)

- 页面切换的趋势分析默认展示“切换耗时”的平均值与P50、P75、P95、P99分位值随时间的趋势变化。
- 点击左上角的“切换耗时”、“慢切换次数”、“慢切换影响设备数”按钮，可以切换页面切换数据的指标计算方式。

指标统计方式：

- P50分位数：指的是一组数据按升序排列后，处于第50%位置对应的值。P75、P90、P99同理。
- 切换耗时：如果开发者有调用reportDrawnCompleted()，则采用reportDrawnCompleted()的被调用时间 - 转场动效的开始时间；否则采用转场动效时长，即：转场动效的结束时间 - 转场动效的开始时间。
- 慢切换次数：切换耗时超过慢切换阈值的次数。
- 慢切换影响设备数：慢切换次数按照设备标识符（系统升级后会重置）去重。

#### 维度分布

页面切换维度分布呈现页面切换数据与应用版本等维度的集中分布关系。

切换右上角下拉筛选可以更新维度分布的计算依据，支持“切换耗时”、“慢切换次数”、“慢切换影响设备数”。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f8/v3/-uCAZNWERfmFj7DdseOB0A/zh-cn_image_0000002748529929.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=CA16F05B62ECDDD907D8AFD3C71D30B9FB9D009C43BAC9C90260509BA7AB6226)

#### TOP问题页面

TOP问题页面呈现的是页面切换慢问题出现频率最高的页面集合。

点击操作栏的“查看”，可以跳转“问题页面详情”，查看指定问题页面的切换情况。

问题页面是基于Ability名称、页面URL、页面名称三者标识的。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fb/v3/yHpXD-NpSNOqDcZtJFrOGQ/zh-cn_image_0000002718930106.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=E7CA4C9B9A010A7F285A3C791B70DF59C34627F0DD1F7F06CC2351064FFF64BC)

|  |  |
| --- | --- |
| **参数** | **说明** |
| Ability名称 | Ability组件的名称 |
| 页面URL | 标识页面位置的唯一路径字符串 |
| 页面名称 | 页面本身的标识符，通常是页面文件的名称 |
| 发生次数 | 此页面发生慢切换的次数 |
| 平均 | 此页面切换耗时的平均值 |
| P50、P75、P95、P99 | 此页面切换耗时的P50、P75、P95、P99分位值 |

#### 问题页面详情

问题页面详情呈现的是某个问题页面的页面切换趋势与维度分布。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d0/v3/Oc0kh4qwS6y971PoE3XRvA/zh-cn_image_0000002719090020.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=5D91EC1167014F9C737C162613BB160D19F7CFCC9DAC3B453F2595C6C1A9FEB5)

该页面呈现的“趋势分析”、“维度分布”与页面切换指标主页相同。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2b/v3/N0kW8Cd4R6WSvn-KWBzE1g/zh-cn_image_0000002718930100.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=716DCB583E1B10F3240D77C9D9D7955820D4ADAC94A3385E226C8777FF7731CD)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9e/v3/5sP59mfEQ7-tdoerQ2_1aQ/zh-cn_image_0000002748529931.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=16E9E20BA18457FF0CC9D0B94ACFC013694629684F507E43263C040C22431C17)

---
title: "指标详情"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-monitoring/agc-help-apms-appfreeze-indicator-details-0000002577660372
fileName: agc-help-apms-appfreeze-indicator-details-0000002577660372
lang: cn
section: "问题处理与运维 > 线上运维与监控 > APMS > 应用冻屏"
updated: "2026-10-09 13:46:54"
---
# 指标详情

用户在使用应用时，如果出现点击无反应或应用无响应等情况，并且持续时间超过一定限制，就会被定义为应用冻屏（AppFreeze），即应用无响应或卡死。这些应用冻屏问题会上报并呈现到应用冻屏指标页面。开发者可以在该页面查看应用冻屏次数、应用冻屏率等趋势、维度分布与Top应用冻屏问题。

1. 登录HarmonyOS 开发者中心，点击“应用管理”。
2. 在左上角的应用列表中选择对应应用/元服务。
3. 左侧导航栏选择“质量和运维 > APMS >故障指标”，进入故障指标主界面
4. 选择“应用冻屏”页签，进入应用冻屏页面。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fc/v3/4Bje-TBnRd27HthQ3LD_1Q/zh-cn_image_0000002768087199.png?HW-CC-KV=V1&HW-CC-Date=20261205T121452Z&HW-CC-Expire=31536000000&HW-CC-Sign=6A09B0FD7029404B7B3218054D9D7C27A54499A696615A00D992A0CE1B0AC85D)
  以下为应用冻屏指标图表对应的筛选条件说明：
  | 筛选条件 | 说明 |
  | --- | --- |
  | 应用版本 | 应用的版本号 |
  | 系统版本 | 应用运行的系统版本 |
  | 设备型号 | 设备型号代码，例如：“ALN-AL00”对应“Mate 60 Pro” |
  | 时间范围 | 筛选数据的时间段，支持以下数据聚合粒度： 天：最长跨度30天，时间支持按天调整小时：最长跨度7天，时间支持按小时调整分钟：最长跨度2天，时间支持按分钟调整 |
  | 系统发布类型 | 鸿蒙OS系统的发布类型，候选值如下： Canary：早期预览版本Beta：公开发布的测试版本Release：正式发布版本 |
  | ROM版本 | 设备终端当前运行的操作系统固件版本 |
  | 故障原因 | 应用冻屏的故障原因分类 |
  | 进程名称 | 应用的运行时的进程名称 |
  | 应用在前台 | 故障发生时，应用是否处于前台 |
  | 故障指纹 | 用于识别和汇聚同类应用冻屏问题的唯一标识 |
5. 点击右下角“展开”按钮可以展开全部的条件筛选区，点击“收起”按钮则将条件筛选区折叠为两行。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/09/v3/cbxWnAUkSyWVIrml1YMQHQ/zh-cn_image_0000002738608552.png?HW-CC-KV=V1&HW-CC-Date=20261205T121452Z&HW-CC-Expire=31536000000&HW-CC-Sign=12A3FD951874311CC9153086F6D7094967BB713A0A2F91ED2F6F50D7E30FF195)

#### 应用冻屏趋势分析

应用冻屏趋势分析呈现应用冻屏数据随时间的变化情况。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dd/v3/j1bJEY6LSKGnoajAJ25bjQ/zh-cn_image_0000002719090262.png?HW-CC-KV=V1&HW-CC-Date=20261205T121452Z&HW-CC-Expire=31536000000&HW-CC-Sign=891926DF6CB355B53E1980EF4C3045D02D139768FF656DB255B1D836A13C45C6)

- 点击左上角的“应用冻屏率”、“应用冻屏次数”、“应用冻屏设备数”按钮，可以切换应用冻屏数据的指标计算方式。
- 点击右上角的“↓”按钮，可以下载当前趋势图表的指标数据。
  - 指标统计方式：
    - 应用冻屏率：应用冻屏次数 / 启动次数。
    - 应用冻屏次数：APP_FREEZE故障次数。
    - 应用冻屏设备数：应用冻屏次数基于设备标识符（系统升级会重置）去重得到。

#### 版本对比

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c9/v3/nRI5uVGUSe-ym87SF_cIkQ/zh-cn_image_0000002748610245.png?HW-CC-KV=V1&HW-CC-Date=20261205T121452Z&HW-CC-Expire=31536000000&HW-CC-Sign=04E57CE6AF99ADB0DADC804528EF746A3CBD348045694A037CD567725D832452)

- 趋势图表默认开启版本对比功能，使用该功能可以对比当前版本与对比版本间的崩溃趋势变化。鼠标悬停在趋势图上时，会展示当前位置的对应时间段的对比数据与优劣化百分比。

当前版本为筛选区指定的应用版本，若筛选区未选择，则为全部版本。

- 通过选择 “对比版本”与“对比时间”，可以指定所需对比的应用版本与时间段，点击“开始对比”按钮，则应用该对比条件并更新图表数据。
- 如暂不需要该功能，可点击 “退出对比”按钮，退出版本对比功能。

#### 维度分布

应用冻屏维度分析呈现应用冻屏数据与应用版本等维度的集中分布关系。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9a/v3/W590isZJSrCancu4Fchd6w/zh-cn_image_0000002719090264.png?HW-CC-KV=V1&HW-CC-Date=20261205T121452Z&HW-CC-Expire=31536000000&HW-CC-Sign=66D545C4D613D2C9C7CDF6ACFCB8472EC5D41FB97060FD3ABFF810612E492124)

- 维度分布图表默认展示应用冻屏的“发生次数”在“应用版本”、“系统版本”、“设备型号”三个维度上的Top5分布情况，展示对应维度值与占比。
- 切换右上角下拉筛选可以更新维度分布的计算依据，支持“发生次数”与“影响设备数”。

#### TOP问题

应用冻屏Top问题呈现的是出现频率最高、最具代表性的故障问题集合。其展示了问题的特征ID、发生次数等基础信息，并且支持跳转查看问题分析报告。

应用冻屏问题是将同类故障及其上报的日志文件进行聚合分析，从而形成统一的问题记录。但是，应用应用冻屏日志文件上报策略为半小时聚合上报一次。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9b/v3/clxTIlBpTPWaUfFhGQnSZw/zh-cn_image_0000002748530167.png?HW-CC-KV=V1&HW-CC-Date=20261205T121452Z&HW-CC-Expire=31536000000&HW-CC-Sign=CED87C401DE463E6138610B4404D3004E6A64F04A77D105BBA9FEA274FD98C6C)

- 点击某一问题右侧操作栏的“查看”，可以跳转“故障分析”，查看当前问题的故障分析报告。
- 如需查看全量问题，可通过点击左下角的“查看更多”，跳转“故障分析”菜单，查看完整的问题列表。

|  |  |
| --- | --- |
| **参数** | **说明** |
| 问题特征ID | 算法汇聚的某一类问题特征标识符 |
| 问题定界 | 问题定界为系统或者应用问题，该列支持APP，SYSTEM |
| 冻屏类型 | 冻屏问题的分类类型，包括： THREAD_BLOCK_6S：应用主线程卡死超时APP_INPUT_BLOCK：用户输入响应超时LIFECYCLE_TIMEOUT：Ability生命周期切换超时 |
| 故障模块 | 故障根因所在的函数栈栈帧 |
| 发生次数(占比) | 此类问题的发生次数与在全量发生次数中的占比 |
| 崩溃设备数(占比) | 发生此类应用冻屏问题的设备数与在全量应用冻屏设备数中的占比 |
| 起止版本 | 发生过此类应用冻屏问题的开始与结束应用版本 |

---
title: "指标详情"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-monitoring/agc-help-apms-appterminate-indicator-details-0000002577660550
fileName: agc-help-apms-appterminate-indicator-details-0000002577660550
lang: cn
section: "问题处理与运维 > 线上运维与监控 > APMS > 应用终止"
updated: "2026-10-09 13:46:54"
---
# 指标详情

应用终止是因为系统资源管控原因而导致的应用被系统终止。通常是因为系统已经处于被资源管控的临界点，而当前应用的运行过程中越过临界点而导致应用被系统终止。这些应用终止问题会上报并呈现到应用终止指标页面。开发者可以在该页面查看应用终止次数、应用终止率等趋势、维度分布与应用终止原因分布。

1. 登录HarmonyOS 开发者中心，点击“应用管理”。
2. 在左上角的应用列表中选择对应应用/元服务。
3. 左侧导航栏选择“质量和运维 > APMS >故障指标”，进入故障指标主界面
4. 选择“应用终止”页签，进入应用终止页面。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ac/v3/K9OkaanaTta1EF63xBCzWw/zh-cn_image_0000002748529157.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=377C15B1AFCE94DA4F65F39A47F0165C83EBA8F86AEA9E6EDCE8A353F218AC84)
  以下为应用终止指标图表对应的筛选条件说明：
  | 筛选条件 | 说明 |
  | --- | --- |
  | 应用版本 | 应用的版本号 |
  | 系统版本 | 应用运行的系统版本 |
  | 设备型号 | 设备型号代码，例如：“ALN-AL00”对应“Mate 60 Pro” |
  | 时间范围 | 筛选数据的时间段，支持以下数据聚合粒度： 天：最长跨度30天，时间支持按天调整小时：最长跨度7天，时间支持按小时调整分钟：最长跨度2天，时间支持按分钟调整 |
  | 系统发布类型 | 鸿蒙OS系统的发布类型，候选值如下： Canary：早期预览版本Beta：公开发布的测试版本Release：正式发布版本 |
  | ROM版本 | 设备终端当前运行的操作系统固件版本。 |
  | 应用在前台 | 故障发生时，应用是否处于前台 |
  | 故障原因 | 应用终止原因分类，详见“应用终止常见原因表” |
5. 点击右下角“展开”按钮可以展开全部的条件筛选区，点击“收起”按钮则将条件筛选区折叠为两行。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/35/v3/yHtQnzzwR8u08i3r-76LrA/zh-cn_image_0000002718929330.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=6E9E2000D9CE1F7F25A4CE5F8E572CA955BC366BE7264F910237AB1080F46D1E)

#### 应用终止趋势分析

应用终止趋势分析呈现应用终止数据随时间的变化情况。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e6/v3/yQdbVgzbTLayCoV6O0Toxw/zh-cn_image_0000002719089258.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=1DB726EFD9A0BFD849FC4EF6A4A9CF1816401421280D50AFF8482973EE93166B)

- 点击左上角的“应用终止率”、“应用终止次数”、“应用终止设备数”按钮，可以切换应用终止数据的指标计算方式。
- 点击右上角的“↓”按钮，可以下载当前趋势图表的指标数据。
  指标统计方式：
  - 应用终止次率：应用终止次数 / 启动次数。
  - 应用终止次数：因系统管控而导致的前台PROCESS_KILL次数。
  - 应用终止次设备数：应用终止次数基于设备标识符（系统升级会重置）去重得到。

#### 版本对比

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cd/v3/A6rasBcNTAW8t52A1q7kJg/zh-cn_image_0000002748529155.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=3796A1369E8D9526A4544A9445F59ED7CDE854C7ABF689F53C7305D6DFC03A9F)

- 趋势图表默认开启版本对比功能，使用该功能可以对比当前版本与对比版本间的崩溃趋势变化。鼠标悬停在趋势图上时，会展示当前位置的对应时间段的对比数据与优劣化百分比。

当前版本为筛选区指定的应用版本，若筛选区未选择，则为全部版本。

- 通过选择 “对比版本”与“对比时间”，可以指定所需对比的应用版本与时间段，点击“开始对比”按钮，则应用该对比条件并更新图表数据。
- 如暂不需要该功能，可点击 “退出对比”按钮，退出版本对比功能。

#### 维度分布

应用终止维度分析呈现应用终止数据与应用版本等维度的集中分布关系。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/44/v3/spPdTUJeRlCCt2KlKRMdAA/zh-cn_image_0000002718929334.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=F8FD020C59DCF74112C629D04D200A00DCFFAE969ECE97B7514D74EE9CAC087B)

- 维度分布图表默认展示应用终止的“发生次数”在“应用版本”、“系统版本”、“设备型号”三个维度上的Top5分布情况，展示对应维度值与占比。
- 切换右上角下拉筛选可以更新维度分布的计算依据，支持“发生次数”与“影响设备数”。

#### 应用终止分布

应用终止分布呈现应用终止数据与应用终止原因（图中为应用终止原因说明）的集中分布关系。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8a/v3/Rbrj5ZL_TPqHp6zfcYyKDA/zh-cn_image_0000002718929332.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=36B867390FA362E76CFA3EDDEE7516287771551690D4221612BD37DE0B0BFA89)

- 应用终止分布图表默认展示应用终止的“发生次数”在“应用终止原因”上的分布情况，展示对应的应用终止次数与占比。左侧饼图展示Top 10应用终止原因，右侧表格展示全部应用终止原因。
- 切换右上角下拉筛选可以更新应用终止分布的计算依据，支持“发生次数”与“影响设备数”。

关于应用终止常见原因，请参见“[App Killed（应用终止）检测](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/appkilled-guidelines)”。

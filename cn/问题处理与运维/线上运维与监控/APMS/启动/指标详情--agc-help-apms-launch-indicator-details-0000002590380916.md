---
title: "指标详情"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-monitoring/agc-help-apms-launch-indicator-details-0000002590380916
fileName: agc-help-apms-launch-indicator-details-0000002590380916
lang: cn
section: "问题处理与运维 > 线上运维与监控 > APMS > 启动"
updated: "2026-10-09 13:46:56"
---
# 指标详情

终端用户使用鸿蒙应用的过程中，可能出现应用启动慢问题，这些问题会上报并呈现到启动指标详情页面。开发者可以在该页面查看启动趋势、慢启动分布与启动阶段耗时。

1. 登录HarmonyOS 开发者中心，点击“应用管理”。
2. 在左上角的应用列表中选择对应应用/元服务。
3. 左侧导航栏选择“质量和运维 > APMS >故障指标”，进入故障指标主界面。
4. 选择“启动”页签，进入启动页面。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cf/v3/hNvHeUQxQAOCBpuegtcEHw/zh-cn_image_0000002718929504.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=B0B3202C6B999769C30B5853255AE86E7799009BA568C7EE45A22D9034BF193D)
  以下为启动指标图表对应的筛选条件说明：
  | 筛选条件 | 说明 |
  | --- | --- |
  | 启动方式 | 应用启动方式，支持： 冷启动：启动时，后台不存在该应用的进程温启动：启动时，应用进程存在，但主实例或页面已被销毁热启动：启动时，应用已在后台运行且进程驻留在内存中 |
  | 应用版本 | 应用的版本号 |
  | 系统版本 | 应用运行的系统版本 |
  | 设备型号 | 设备型号代码，例如：“ALN-AL00”对应“Mate 60 Pro” |
  | 进程名称 | 应用的运行时的进程名称 |
  | 慢启动阈值 | 超过阈值的启动视为慢启动 |
  | 系统发布类型 | 鸿蒙OS系统的发布类型，候选值如下： Canary：早期预览版本Beta：公开发布的测试版本Release：正式发布版本 |
  | 时间范围 | 筛选数据的时间段，支持以下数据聚合粒度： 天：最长跨度30天，时间支持按天调整小时：最长跨度7天，时间支持按小时调整分钟：最长跨度2天，时间支持按分钟调整 |
5. 点击“慢启动阈值”右侧的齿轮，可以为当前选中的设备型号（如未选择则是全部设备型号）配置“冷启动”、“温启动”、“慢启动”阈值。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a/v3/xJ_piGGpR6mDinRrdQ7nEA/zh-cn_image_0000002719089430.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=46AD04E9E69EDCC3DD81565E7241504FA1396E552137C464453AA6798D7C49CB)

#### 启动趋势

启动趋势呈现启动与慢启动数据随时间的变化情况。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/46/v3/irlBxlcUSBqAnQviWe8bMA/zh-cn_image_0000002748609409.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=73E7CF67C053C45A5F5E5BDEF4A2A6E9546E1601A6FFFD817722A905C1FE3C9E)

- 左图“启动耗时&启动次数”图表，呈现了启动耗时的平均值、P50、P75、P90、P99分位数曲线趋势图，启动次数与慢启动次数的柱形趋势图。
- 右图“慢启动趋势”图表呈现了慢启动率随时间变化的曲线图。

指标统计方式：

- P50分位数：指的是一组数据按升序排列后，处于第50%位置对应的值。P75、P90、P99同理。
- 慢启动率：慢启动次数 / 启动次数。

以下为启动耗时统计方式说明：

| 是否调用reportDrawnCompleted() | 启动方式 | 说明 |  |
| --- | --- | --- | --- |
| 是 | 冷启动 | extend_time - laun_to_start_ability_dur - startability_processstart_dur - processstart_to_appattach_dur |  |
| 热启动、温启动 | extend_time - laun_to_start_ability_dur - startability_appforeground_dur |  |  |
| 否 | 冷启动 | 首帧完成时延 - laun_to_start_ability_dur - startability_processstart_dur - processstart_to_appattach_dur | 说明： [首帧完成时延](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-profiler-launch-case)：手指离开屏幕到首帧绘制结束时间，其他字段说明在[启动耗时事件介绍](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/hiappevent-watcher-app-launch-event) |
| 热启动、温启动 | 首帧完成时延- laun_to_start_ability_dur - startability_appforeground_dur |  |  |

#### 维度分布

启动维度分布呈现启动数据与应用版本等维度的集中分布关系。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/db/v3/ovG5f3ssTMiW6Wn-lRxb_A/zh-cn_image_0000002719089428.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=9397BAFCEED9DE63CE66400351FEE49E632507B7942B6C0491EC712173826DAB)

- 维度分布图表默认展示“慢启动次数”在“应用版本”、“系统版本”、“设备型号”三个维度上的TOP5分布情况，展示对应维度值的占比。
- 切换右上角下拉筛选可以更新维度分布的计算依据，支持“慢启动次数”与“平均整体耗时”。

#### 启动阶段耗时

启动阶段耗时呈现启动数据在如下各个阶段平均值与P75、P90、P99分位值。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d0/v3/TDknJe9YQZqwPihy4EaWEg/zh-cn_image_0000002748609407.png?HW-CC-KV=V1&HW-CC-Date=20261205T121453Z&HW-CC-Expire=31536000000&HW-CC-Sign=C8AA51575906C34C0C1F32EB15AC1B6141204DB78BD2129D3126D9267A2CEAEA)

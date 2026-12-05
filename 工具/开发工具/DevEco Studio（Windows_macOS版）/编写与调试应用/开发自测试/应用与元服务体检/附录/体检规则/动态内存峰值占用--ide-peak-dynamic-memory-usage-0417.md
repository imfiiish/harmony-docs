---
title: "动态内存峰值占用"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-peak-dynamic-memory-usage-0417
fileName: ide-peak-dynamic-memory-usage-0417
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 编写与调试应用 > 开发自测试 > 应用与元服务体检 > 附录 > 体检规则"
updated: "2026-11-28 01:34:44"
---
# 动态内存峰值占用

#### 规则详情

应用/元服务完成操作后，各类应用在后台的内存占用峰值应≤1300MB；应用完成操作后切换到后台，静置3min以后采集内存占用。

#### 检测逻辑

1. 执行hdc shell。
2. 执行hidumper --mem <进程pid>命令，获取如图Pss字段。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8b/v3/YNMvXnJIQyW7aTBJ4sSe-Q/zh-cn_image_0000002792863758.png?HW-CC-KV=V1&HW-CC-Date=20261205T121128Z&HW-CC-Expire=31536000000&HW-CC-Sign=44E32F1C9516BED746A1F1A246C5AC83205DD4A0059090DF2646CFDDEAFCE78E)

#### 计算逻辑

执行多轮测试，取最大Pss值为内存占用峰值，内存占用须小于1300MB。

---
title: "后台CPU占用峰值"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-peak-background-cpu-usage-0420
fileName: ide-peak-background-cpu-usage-0420
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 编写与调试应用 > 开发自测试 > 应用与元服务体检 > 附录 > 体检规则"
updated: "2026-11-28 01:34:47"
---
# 后台CPU占用峰值

#### 规则详情

应用/元服务后台CPU占用峰值：应用/元服务切换到后台等待3min后，开始采集3min内CPU Load < 5%。

#### 检测逻辑

1. 执行hdc shell。
2. 执行hidumper --cpuusage <进程pid>命令，获取总的CPU使用率。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5c/v3/4OJgVvaxQ62OnkDwIP-Pfw/zh-cn_image_0000002793023214.png?HW-CC-KV=V1&HW-CC-Date=20261205T121128Z&HW-CC-Expire=31536000000&HW-CC-Sign=382D346291904E9F44BC0D319BA9B26A50D8C5BC11D79D6119B85D2B4BE26E6A)

#### 计算逻辑

执行多轮测试，取最大值为CPU占用峰值，CPU占用率须小于5%。

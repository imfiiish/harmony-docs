---
title: "前台场景内存峰值占用"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-peak-foreground-memory-usage-0418
fileName: ide-peak-foreground-memory-usage-0418
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 编写与调试应用 > 开发自测试 > 应用与元服务体检 > 附录 > 体检规则"
updated: "2026-11-28 01:34:46"
---
# 前台场景内存峰值占用

#### 规则详情

应用/元服务前台场景峰值内存占用：应用在前台且亮屏使用过程的内存占用应≤1500MB。

#### 检测逻辑

1. 执行hdc shell。
2. 执行hidumper --mem <进程pid>命令，获取如图Pss字段。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4f/v3/modMF3GbQm6sJEGM30EH_A/zh-cn_image_0000002793022480.png?HW-CC-KV=V1&HW-CC-Date=20261205T121128Z&HW-CC-Expire=31536000000&HW-CC-Sign=A454CAF801A4F03BAD025EAAC90233B601AB52F107EE115961EF4C660AE43491)

#### 计算逻辑

执行多轮测试，取最大Pss值为占用峰值，内存占用小于1500MB。

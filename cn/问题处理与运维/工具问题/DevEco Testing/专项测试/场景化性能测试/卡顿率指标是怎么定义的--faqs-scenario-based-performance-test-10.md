---
title: "卡顿率指标是怎么定义的"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-scenario-based-performance-test-10
fileName: faqs-scenario-based-performance-test-10
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Testing > 专项测试 > 场景化性能测试"
updated: "2026-10-27 03:15:31"
---
# 卡顿率指标是怎么定义的

卡顿率是指在一段动效区间内累计的丢帧时长，用于评估整个动效时段的画面流畅度。卡顿率的值是累计丢帧时长与动效时长的比值，单位为ms/s。

单帧丢帧时长等于实际上屏时间减去期望上屏时间。上屏时间可在trace图形子系统的present线程中查看，取泳道结束点。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/da/v3/myx3EGc7SSujhHG5TlJJeg/zh-cn_image_0000002624478980.png?HW-CC-KV=V1&HW-CC-Date=20261205T121406Z&HW-CC-Expire=31536000000&HW-CC-Sign=4328B7565C1DFDE2BDD6B359CE9F2F7A383A3D83270B4E8DE8CE21A21C0E3733)

---
title: "如何结合trace，分析卡顿率指标异常问题"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-scenario-based-performance-test-12
fileName: faqs-scenario-based-performance-test-12
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Testing > 专项测试 > 场景化性能测试"
updated: "2026-10-27 03:15:31"
---
# 如何结合trace，分析卡顿率指标异常问题

下载并打开trace后，通过上报的Present ID字段搜索，可快速定位问题点。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3e/v3/jsw03qDjSG6gjGk-WvmKPg/zh-cn_image_0000002624638878.png?HW-CC-KV=V1&HW-CC-Date=20261205T121406Z&HW-CC-Expire=31536000000&HW-CC-Sign=6E1DA04870BB286E536C20D8981BFFF70E162D1F32DB474297792FBA0F3DB44D)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a1/v3/l6P2agLKQgCGdU8hGrLqBg/zh-cn_image_0000002654838299.png?HW-CC-KV=V1&HW-CC-Date=20261205T121406Z&HW-CC-Expire=31536000000&HW-CC-Sign=BE62E53F18D3ED369589669F33AEECE8B2BCDE121B597D30140DA7D61BCE6ADD)

上图中，99009这一帧在屏幕上持续了33ms，超出应持续的16.6ms，被统计为丢1帧。

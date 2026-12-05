---
title: "方案设计"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/reusable-runtime-state-design
fileName: reusable-runtime-state-design
lang: cn
section: "开发与测试 > 元服务开发 > 元服务指南 > ArkTS开发元服务 > 元服务开发指导 > 应用和元服务可复用设计 > 运行态可复用设计"
updated: "2026-11-27 07:15:02"
---
# 方案设计

运行态可分可合开发，不需要将元服务相同的功能代码复用到应用中，所以建议应用和元服务可以创建不同的工程进行开发。应用/元服务需要通过系统提供的嵌入式运行元服务的能力，实现将元服务的页面嵌入到应用/元服务中运行，完成对元服务的功能复用。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0a/v3/AsUm-lA6RtmymhQeDShY8g/zh-cn_image_0000002780691800.png?HW-CC-KV=V1&HW-CC-Date=20261205T121330Z&HW-CC-Expire=31536000000&HW-CC-Sign=E9308192048958EEEF2849B908E3133674425BD731EED03338E829C7E5BF18E7)

---
title: "是否支持#include <memory_resource>和std::pmr::vector"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkts-149
fileName: faqs-arkts-149
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > ArkTS语言 > ArkTS线程模型和并发"
updated: "2026-10-27 03:20:32"
---
# 是否支持#include <memory_resource>和std::pmr::vector

暂时不支持。

C++从C++17标准开始正式支持 <memory_resource> 和std::pmr::vector等“多态内存资源”容器，开发者可以直接在sdk下查询到当前llvm版本是15.0.4，暂时不支持部分C++17高级特性。

Windows：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9f/v3/U46FkGNJRW-VFj17jFnA0A/zh-cn_image_0000002654795261.png?HW-CC-KV=V1&HW-CC-Date=20261205T121413Z&HW-CC-Expire=31536000000&HW-CC-Sign=237F2836B269B9240573ACDBF16C0D3EDBE9CF196616632E4E683C95051F2017)

Mac：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/34/v3/xYT0BX3lT2a4lWvDV2ontw/zh-cn_image_0000002624635792.png?HW-CC-KV=V1&HW-CC-Date=20261205T121413Z&HW-CC-Expire=31536000000&HW-CC-Sign=76D4A7C6A12EAE468752E9B65B723DC0EBCFFDA2574B7BD842E7BCC23086F9B0)

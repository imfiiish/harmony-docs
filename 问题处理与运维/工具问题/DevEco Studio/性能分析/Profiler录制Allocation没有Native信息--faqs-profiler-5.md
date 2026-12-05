---
title: "Profiler录制Allocation没有Native信息"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-profiler-5
fileName: faqs-profiler-5
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Studio > 性能分析"
updated: "2026-10-27 03:14:39"
---
# Profiler录制Allocation没有Native信息

**解决措施**

取消勾选Run > Edit Configurations > Diagnostics 内的Address Sanitizer、Thread Sanitizer、Hardware-Assisted Address Sanitizer选项重新运行应用录制即可。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/be/v3/NauYjEOsQVe4llBzVGe3tQ/zh-cn_image_0000002624638716.png?HW-CC-KV=V1&HW-CC-Date=20261205T121404Z&HW-CC-Expire=31536000000&HW-CC-Sign=A1845A9DA517F180532E18FAEFAB0DA312C39B35A51D9BFEDF8DB297DAC7CE1E)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/34/v3/pME_WZb5Sg6xUZnJIesDtw/zh-cn_image_0000002654838129.png?HW-CC-KV=V1&HW-CC-Date=20261205T121404Z&HW-CC-Expire=31536000000&HW-CC-Sign=13AA30D3B56EDA4D6D262A90B13CD62F7676787E249E8F9D0F99768AA9138C29)

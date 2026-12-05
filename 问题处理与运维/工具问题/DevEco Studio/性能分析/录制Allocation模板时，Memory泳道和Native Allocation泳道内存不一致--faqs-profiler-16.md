---
title: "录制Allocation模板时，Memory泳道和Native Allocation泳道内存不一致"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-profiler-16
fileName: faqs-profiler-16
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Studio > 性能分析"
updated: "2026-10-27 03:14:48"
---
# 录制Allocation模板时，Memory泳道和Native Allocation泳道内存不一致

**问题现象**

录制Allocation模板时，Memory泳道和Native Allocation泳道内存不一致。

**可能原因**

Memory泳道内是所选择应用的实际物理内存占用（Proportional Set Size, PSS），Native Allocation泳道展示的是应用在运行过程中动态向操作系统申请的虚拟内存，并不代表实际物理内存占用。

**解决措施**

开始录制前，单击工具控制栏中的![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cf/v3/E9o9q_KwSB6g46z1GqAR4w/zh-cn_image_0000002654838133.png?HW-CC-KV=V1&HW-CC-Date=20261205T121404Z&HW-CC-Expire=31536000000&HW-CC-Sign=B9D200DA4242ED4E95256CF373EAF26F8B8DB4308A25F600A84152BF6F01D570)按钮，设置最小跟踪内存（Native Allocation Filter Size）为0或极小值，以采集更多甚至全量的虚拟内存分配事件，让Native Allocation泳道与Memory泳道的数据变化量接近。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1d/v3/dtm8CKFFTryYPtlixcwWaQ/zh-cn_image_0000002624478816.png?HW-CC-KV=V1&HW-CC-Date=20261205T121404Z&HW-CC-Expire=31536000000&HW-CC-Sign=7C08318B319E1005AB69EFCD6140AA41486D1A7E1360C33639E3E0FE5D71855E)

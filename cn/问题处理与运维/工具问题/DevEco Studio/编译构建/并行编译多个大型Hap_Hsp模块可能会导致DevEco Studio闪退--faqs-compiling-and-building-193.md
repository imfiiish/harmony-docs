---
title: "并行编译多个大型Hap/Hsp模块可能会导致DevEco Studio闪退"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-compiling-and-building-193
fileName: faqs-compiling-and-building-193
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Studio > 编译构建"
updated: "2026-10-27 03:15:15"
---
# 并行编译多个大型Hap/Hsp模块可能会导致DevEco Studio闪退

**问题现象**

当应用包含了多个Hap/Hsp，每个模块的代码量都是100万行级别，直接点击DevEco Studio的构建（点击Build然后点击Build Hap(s)/APP(s)）之后DevEco Studio工具出现闪退。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/36/v3/6l4hAlK5RRyKkBWIPGGJuw/zh-cn_image_0000002654838039.png?HW-CC-KV=V1&HW-CC-Date=20261205T121403Z&HW-CC-Expire=31536000000&HW-CC-Sign=F5E2E782A4EE372ABACD3BD72566E360FE34D1B67712172EC5D892932703DB61)

**可能原因**

单个模块代码量大于100万行时单模块编译消耗内存大于5G，4个以上的模块并行编译内存会达到20G导致系统内存不足。

**解决措施**

将并行编译改为串行编译执行。在DevEco Studio上依次选中每个模块再点击编译(左侧选中模块，然后点击Build,再点击第一个按钮Make Module 'xxx')。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2e/v3/jVp5IRQWS8C2BGzz5f7FlA/zh-cn_image_0000002624478726.png?HW-CC-KV=V1&HW-CC-Date=20261205T121403Z&HW-CC-Expire=31536000000&HW-CC-Sign=0167ABD1F6C209D9A72A989734F45B10C4D42D3289A87D1C93B424326D276EE6)

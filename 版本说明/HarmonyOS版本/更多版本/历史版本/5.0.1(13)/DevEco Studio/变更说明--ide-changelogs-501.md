---
title: "变更说明"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/ide-changelogs-501
fileName: ide-changelogs-501
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 历史版本 > 5.0.1(13) > DevEco Studio"
updated: "2026-11-30 09:44:09"
---
# 变更说明

#### 5.0.5.200至5.0.5.300

#### 编译构建对卡片引用HSP增加校验

升级到DevEco Studio 5.0.1 Release（5.0.5.300）及以上版本，Form卡片直接或间接引用HSP的场景，编译构建会报错。

**变更影响**

如果历史工程使用了Form卡片并且在卡片页面文件（form_config.json文件src字段对应的值）中直接或间接引用了HSP模块，则编译会报错，并提示相关文件。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1a/v3/Ugyx9EkIRd6H9bs7rQ33Xg/zh-cn_image_0000002300332792.png?HW-CC-KV=V1&HW-CC-Date=20261205T121117Z&HW-CC-Expire=31536000000&HW-CC-Sign=4DD613B843FDEF7E84D70D232CBB464C2178C593FC72322F1A1A35A681EE3059)

**适配指导**

根据报错提示的信息，找到直接或间接引用HSP的卡片文件，将对应的HSP模块移除，并修改为引用HAR模块的方式。

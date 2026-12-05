---
title: "编译报错“Duplicate 'Module-Abilities' object names detected.”"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-compiling-and-building-167
fileName: faqs-compiling-and-building-167
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Studio > 编译构建"
updated: "2026-10-27 03:15:13"
---
# 编译报错“Duplicate 'Module-Abilities' object names detected.”

**错误描述**

Module-Abilities对象名称重复。

**可能原因**

依赖的HAR模块中module.json5的abilities数组中存在重复的ability对象名称。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/91/v3/nfyP39WrT7WjT53LPAxyHg/zh-cn_image_0000002654837963.png?HW-CC-KV=V1&HW-CC-Date=20261205T121402Z&HW-CC-Expire=31536000000&HW-CC-Sign=784F8857185D0D5AF2A5047689C2877B808512F5FAEB17F6A287F421BFF3F43A)

**解决措施**

检查依赖的HAR模块在module.json5文件中的abilities字段，确保每个ability的name唯一。

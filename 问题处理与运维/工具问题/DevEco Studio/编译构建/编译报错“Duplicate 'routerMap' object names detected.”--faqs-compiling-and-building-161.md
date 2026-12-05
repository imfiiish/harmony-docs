---
title: "编译报错“Duplicate 'routerMap' object names detected.”"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-compiling-and-building-161
fileName: faqs-compiling-and-building-161
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Studio > 编译构建"
updated: "2026-10-27 03:15:13"
---
# 编译报错“Duplicate 'routerMap' object names detected.”

**错误描述**

routerMap配置中存在重复名称。

**可能原因**

当前模块的router_map.json文件中存在name重复的routerMap配置，或者当前模块与依赖模块之间存在name重复的routerMap配置。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/32/v3/iBj_5L0dSF23d5Vlml91jQ/zh-cn_image_0000002624478642.png?HW-CC-KV=V1&HW-CC-Date=20261205T121402Z&HW-CC-Expire=31536000000&HW-CC-Sign=5EB60A4950E265AC489DE32A87D5B00EDE2DEC9B61EB402F278B1B8798B9A458)

**解决措施**

修改router_map.json文件中的name字段，确保其值唯一。

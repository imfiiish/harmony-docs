---
title: "编译报错“Only one default card can be configured in the form_config.json file”"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-compiling-and-building-39
fileName: faqs-compiling-and-building-39
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Studio > 编译构建"
updated: "2026-10-27 03:15:01"
---
# 编译报错“Only one default card can be configured in the form_config.json file”

**问题现象**

DevEco Studio编译失败。提示：Only one default card can be configured in the form_config.json file。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/60/v3/_zs_86DARXyHFUI03I5crA/zh-cn_image_0000002624638410.png?HW-CC-KV=V1&HW-CC-Date=20261205T121402Z&HW-CC-Expire=31536000000&HW-CC-Sign=FC93CB82752B5B7C9C9B2534B4D66064BE5F073AC7C3BE36A3BECF87054B9BBD)

**问题原因**

从DevEco Studio NEXT Developer Preview2版本开始，新增规则：卡片的配置文件中isDefault不可缺省。每个UIAbility有且只有一个默认卡片。

**解决措施**

进入对应module.json5文件，选择唯一默认卡片。将其他卡片的isDefault字段设置为false。

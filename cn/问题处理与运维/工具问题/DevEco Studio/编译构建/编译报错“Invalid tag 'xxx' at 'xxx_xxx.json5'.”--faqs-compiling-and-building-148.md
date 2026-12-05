---
title: "编译报错“Invalid tag 'xxx' at 'xxx/xxx.json5'.”"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-compiling-and-building-148
fileName: faqs-compiling-and-building-148
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Studio > 编译构建"
updated: "2026-10-27 03:15:12"
---
# 编译报错“Invalid tag 'xxx' at 'xxx/xxx.json5'.”

**错误描述**

在xxx/xxx.json5文件中存在无效的tag标签“xxx”。

**可能原因**

在项目根目录的oh-package.json5文件中定义parameterFile参数配置文件的配置版本号时，使用的tag标签包含不符合要求的字符。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d9/v3/PCPWqBPTQ0KPshVS1zEnoQ/zh-cn_image_0000002624478632.png?HW-CC-KV=V1&HW-CC-Date=20261205T121402Z&HW-CC-Expire=31536000000&HW-CC-Sign=69A608D2D27AFE0869095B3EB784C9932A11A733A994244A9855D76B970EAFAE)

**解决措施**

确保parameterFile中定义的tag标签仅由字母、数字、“.”、“-”或“_”组成，必须以字母或数字开头，长度不超过 60 个字符，且不能配置为latest。

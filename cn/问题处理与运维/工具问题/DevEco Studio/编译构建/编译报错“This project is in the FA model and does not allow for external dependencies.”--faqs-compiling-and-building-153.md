---
title: "编译报错“This project is in the FA model and does not allow for external dependencies.”"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-compiling-and-building-153
fileName: faqs-compiling-and-building-153
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Studio > 编译构建"
updated: "2026-10-27 03:15:12"
---
# 编译报错“This project is in the FA model and does not allow for external dependencies.”

**错误描述**

FA模型项目不得依赖外部项目模块。

**可能原因**

在FA模型项目中，build-profile.json5文件的srcPath字段引用了外部项目模块。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f2/v3/bH6FJ2t8RPqkglJPNXdJZw/zh-cn_image_0000002654837947.png?HW-CC-KV=V1&HW-CC-Date=20261205T121402Z&HW-CC-Expire=31536000000&HW-CC-Sign=303EF68ECDF6659B7443650E5BA96CE88526CC3ACA4E4BA7C567791EA3391F8B)

**解决措施**

在项目根目录的build-profile.json5文件中，移除srcPath字段依赖的外部项目模块。

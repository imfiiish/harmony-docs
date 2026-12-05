---
title: "如何解决编译报错“Declaration merging is not supported(arkts-no-decl-merging)” 或 “Cannot redeclare block-scoped variable 'xxx'”的问题"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-compiling-and-building-127
fileName: faqs-compiling-and-building-127
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Studio > 编译构建"
updated: "2026-10-27 03:15:11"
---
# 如何解决编译报错“Declaration merging is not supported(arkts-no-decl-merging)” 或 “Cannot redeclare block-scoped variable 'xxx'”的问题

**问题现象**

在不同的文件中声明相同变量、interface、enum等类型，DevEco Studio不报错，但编译时会报错。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/30/v3/G9m5Oq25QFG_fyEkX1Rsfw/zh-cn_image_0000002624478606.png?HW-CC-KV=V1&HW-CC-Date=20261205T121402Z&HW-CC-Expire=31536000000&HW-CC-Sign=9BBF4497BEB0055435A09FF452CAE89FD1D17F7E3FAC456A39853DBF127CD88F)

**解决方案**

如果文件中不包含export关键字，该文件将视为全局命名空间的一部分。

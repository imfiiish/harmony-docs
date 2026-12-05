---
title: "编译报错“The srcPath is not a relative path：xxx”"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-compiling-and-building-138
fileName: faqs-compiling-and-building-138
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Studio > 编译构建"
updated: "2026-10-27 03:15:11"
---
# 编译报错“The srcPath is not a relative path：xxx”

**错误描述**

srcPath字段配置值必须为相对路径。

**可能原因**

开发者在hvigorconfig.ts文件中使用includeNode方法时，srcPath必须是相对路径。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/74/v3/ZXwhFZB4TF-qRynNdb5wOQ/zh-cn_image_0000002654837933.png?HW-CC-KV=V1&HW-CC-Date=20261205T121402Z&HW-CC-Expire=31536000000&HW-CC-Sign=B0D7A3B90A8FF60DBB748954A40AA9C9F85CCF59B5DA4F8504C46EBA2C401F05)

**解决措施**

确保项目的hvigorconfig.ts文件中使用includeNode时的传参srcPath为相对路径。

**参考链接**

[Hvigor脚本文件](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hvigor-life-cycle#section810245135914)

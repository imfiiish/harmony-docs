---
title: "编译报错“There are some dependency names that are inconsistent with the actual package names”"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-compiling-and-building-144
fileName: faqs-compiling-and-building-144
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Studio > 编译构建"
updated: "2026-10-27 03:15:12"
---
# 编译报错“There are some dependency names that are inconsistent with the actual package names”

**错误描述**

依赖名称与包名称不匹配。

**可能原因**

依赖名称与依赖包中oh-package.json5文件的name字段不一致。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7a/v3/6aTS5YrnQbKzTXR8SOnxqQ/zh-cn_image_0000002654797987.png?HW-CC-KV=V1&HW-CC-Date=20261205T121402Z&HW-CC-Expire=31536000000&HW-CC-Sign=8C9465A82139426814CBF9D5218F38DF773FB7277C19BD3D286DDA06FB0548D1)

**解决措施**

将依赖名修改为依赖包在oh-package.json5中定义的name。

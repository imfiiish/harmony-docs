---
title: "编译报错“The version number of the module must be a string, but received a xxx.”"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-compiling-and-building-152
fileName: faqs-compiling-and-building-152
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Studio > 编译构建"
updated: "2026-10-27 03:15:12"
---
# 编译报错“The version number of the module must be a string, but received a xxx.”

**错误描述**

模块版本号必须为字符串类型。

**可能原因**

模块下的oh-package.json5文件中，version字段的配置值必须为字符串类型。

**解决措施**

在模块的oh-package.json5文件中，将version字段的值修改为字符串类型。

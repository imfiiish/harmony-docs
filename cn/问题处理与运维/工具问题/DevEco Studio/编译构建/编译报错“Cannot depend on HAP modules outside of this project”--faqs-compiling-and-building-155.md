---
title: "编译报错“Cannot depend on HAP modules outside of this project”"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-compiling-and-building-155
fileName: faqs-compiling-and-building-155
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Studio > 编译构建"
updated: "2026-10-27 03:15:12"
---
# 编译报错“Cannot depend on HAP modules outside of this project”

**错误描述**

不要依赖项目外部的HAP模块。

**可能原因**

项目根目录下的build-profile.json5文件中，srcPath字段引用了项目外部的 HAP 模块。

**解决措施**

使用HSP或HAR模块来替代项目外的HAP模块。

---
title: "一个工程可以同时开发应用和元服务吗？"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-technology-6
fileName: faqs-technology-6
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 元服务开发 > 技术"
updated: "2026-10-27 03:14:23"
---
# 一个工程可以同时开发应用和元服务吗？

可以通过DevEco Studio可以创建应用与元服务的混合工程。

建议先创建一个应用工程，然后在工程内创建元服务模块。

元服务只能使用元服务API集，应用不受此限制。打包为元服务的模块不能使用元服务API集之外的API，否则编译报错无法生成目标二进制安装包。

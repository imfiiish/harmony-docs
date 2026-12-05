---
title: "HAR包是否支持依赖传递"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-package-structure-38
fileName: faqs-package-structure-38
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > 程序包结构"
updated: "2026-10-27 03:20:19"
---
# HAR包是否支持依赖传递

**问题现象**

例如，有三个HAR分别为A、B、C，A依赖B，B依赖C。A可以直接引用C的资源。

**解决措施**

A不能直接引用C的资源。A需直接依赖C，才能进行引用。

---
title: "是否允许HAR的循环依赖"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-package-structure-16
fileName: faqs-package-structure-16
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > 程序包结构"
updated: "2026-10-27 03:20:19"
---
# 是否允许HAR的循环依赖

不允许循环依赖。可以把公共部分放到一个共享包中，或者使用[HAR模块间动态import依赖解耦](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-dynamic-import#har模块间动态import依赖解耦)。

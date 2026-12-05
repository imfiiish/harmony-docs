---
title: "如何判断应用可被卸载"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-package-structure-14
fileName: faqs-package-structure-14
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > 程序包结构"
updated: "2026-10-27 03:20:19"
---
# 如何判断应用可被卸载

1. 使用bundleManager.getApplicationInfo获取应用程序信息。
2. ApplicationInfo具有removable属性，可用于判断应用是否可卸载。

**参考链接**

[ApplicationInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-bundlemanager-applicationinfo)

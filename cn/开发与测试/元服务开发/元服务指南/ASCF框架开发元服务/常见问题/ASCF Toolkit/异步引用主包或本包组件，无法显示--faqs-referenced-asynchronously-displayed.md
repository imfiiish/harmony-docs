---
title: "异步引用主包或本包组件，无法显示"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/faqs-referenced-asynchronously-displayed
fileName: faqs-referenced-asynchronously-displayed
lang: cn
section: "开发与测试 > 元服务开发 > 元服务指南 > ASCF框架开发元服务 > 常见问题 > ASCF Toolkit"
updated: "2026-11-27 07:14:58"
---
# 异步引用主包或本包组件，无法显示

**问题现象：**

在使用本包或者主包的组件时，给组件加了占位符，运行组件显示不了。

**可能原因：**

主包的组件或者是普通分包的组件，不支持异步使用。

**解决措施：**

去掉占位符即可，主包的组件或者是普通分包是可以不需要异步使用主包或者本包的组件。

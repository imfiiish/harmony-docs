---
title: "如何全局存储WebController"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkweb-60
fileName: faqs-arkweb-60
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > Web框架 > Web开发（ArkWeb）"
updated: "2026-10-27 10:01:19"
---
# 如何全局存储WebController

**问题场景：**

需要全局存储多个WebController对象，目前使用将Map存入AppStorage的方式不生效。

**解决方案：**

目前AppStorage中不支持存储Map类型的数据，因为Map不能被JSON序列化。可以改为使用数组类型存储，或者将Map转换为String类型，因为AppStorage只支持存储String类型的数据。

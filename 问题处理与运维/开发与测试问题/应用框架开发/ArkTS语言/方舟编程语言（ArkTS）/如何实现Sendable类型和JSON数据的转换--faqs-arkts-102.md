---
title: "如何实现Sendable类型和JSON数据的转换"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkts-102
fileName: faqs-arkts-102
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > ArkTS语言 > 方舟编程语言（ArkTS）"
updated: "2026-10-27 03:20:34"
---
# 如何实现Sendable类型和JSON数据的转换

可以通过从API version 12开始支持的，ArkTS新增的[ArkTSUtils.ASON](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-arkts-utils-ason)工具实现。

ASON支持解析JSON字符串并生成共享数据，用于跨并发域传输。ASON还支持将共享数据转换为JSON字符串。

---
title: "A持有B，B引用A的场景会不会导致内存泄漏"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkts-107
fileName: faqs-arkts-107
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > ArkTS语言 > 方舟编程语言（ArkTS）"
updated: "2026-10-27 03:20:36"
---
# A持有B，B引用A的场景会不会导致内存泄漏

方舟虚拟机的内存管理和GC使用根可达算法，该算法能解决循环引用问题，避免A引用B、B引用A的内存泄漏。

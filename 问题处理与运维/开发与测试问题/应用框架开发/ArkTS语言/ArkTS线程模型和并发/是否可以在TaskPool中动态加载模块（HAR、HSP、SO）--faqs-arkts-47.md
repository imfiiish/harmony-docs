---
title: "是否可以在TaskPool中动态加载模块（HAR、HSP、SO）"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkts-47
fileName: faqs-arkts-47
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > ArkTS语言 > ArkTS线程模型和并发"
updated: "2026-10-27 03:20:30"
---
# 是否可以在TaskPool中动态加载模块（HAR、HSP、SO）

TaskPool的动态加载能力与主线程相同。然而，TaskPool线程加载后，由于模块化线程隔离，无法被主线程复用。

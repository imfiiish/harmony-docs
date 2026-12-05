---
title: "系统多线程模型是什么样的"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkts-32
fileName: faqs-arkts-32
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > ArkTS语言 > ArkTS线程模型和并发"
updated: "2026-10-27 03:20:25"
---
# 系统多线程模型是什么样的

ArkTS 提供 TaskPool API 支持多线程开发，长耗时任务可使用 Worker。Worker 的数量限制为 64 个。

建议在Native侧使用FFRT线程池，而 pthread 线程的数量则不受限制。

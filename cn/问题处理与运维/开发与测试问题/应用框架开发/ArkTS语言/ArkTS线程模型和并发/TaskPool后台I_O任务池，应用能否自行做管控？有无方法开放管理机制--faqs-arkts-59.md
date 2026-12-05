---
title: "TaskPool后台I/O任务池，应用能否自行做管控？有无方法开放管理机制"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkts-59
fileName: faqs-arkts-59
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > ArkTS语言 > ArkTS线程模型和并发"
updated: "2026-10-27 03:20:30"
---
# TaskPool后台I/O任务池，应用能否自行做管控？有无方法开放管理机制

1. TaskPool后台线程的数量由负载和硬件决定，无法直接管控。仅支持通过串行队列和任务组机制进行任务控制。

2. I/O任务池由底层进行调度，无法自行管控。

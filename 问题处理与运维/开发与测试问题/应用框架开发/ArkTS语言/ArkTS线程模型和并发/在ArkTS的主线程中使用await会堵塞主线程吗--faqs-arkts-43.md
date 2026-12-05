---
title: "在ArkTS的主线程中使用await会堵塞主线程吗"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkts-43
fileName: faqs-arkts-43
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > ArkTS语言 > ArkTS线程模型和并发"
updated: "2026-10-27 03:20:30"
---
# 在ArkTS的主线程中使用await会堵塞主线程吗

await会挂起当前异步任务，等待条件满足后唤醒执行，主线程可处理其他任务。

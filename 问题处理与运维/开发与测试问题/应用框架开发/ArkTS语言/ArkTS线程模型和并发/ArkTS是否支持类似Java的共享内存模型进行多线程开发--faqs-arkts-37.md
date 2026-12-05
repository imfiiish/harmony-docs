---
title: "ArkTS是否支持类似Java的共享内存模型进行多线程开发"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkts-37
fileName: faqs-arkts-37
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > ArkTS语言 > ArkTS线程模型和并发"
updated: "2026-10-27 03:20:28"
---
# ArkTS是否支持类似Java的共享内存模型进行多线程开发

无法通过加锁的方式实现多个线程同时对同一个内存对象进行操作。

ArkTS采用Actor并发模型，线程间内存隔离，目前仅支持SharedArrayBuffer和Native层对象的共享。

**参考链接**

[多线程并发概述](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/multi-thread-concurrency-overview)

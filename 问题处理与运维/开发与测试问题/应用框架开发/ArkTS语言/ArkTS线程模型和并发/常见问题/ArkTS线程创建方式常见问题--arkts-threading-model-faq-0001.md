---
title: "ArkTS线程创建方式常见问题"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/arkts-threading-model-faq-0001
fileName: arkts-threading-model-faq-0001
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > ArkTS语言 > ArkTS线程模型和并发 > 常见问题"
updated: "2026-10-27 03:21:47"
---
# ArkTS线程创建方式常见问题

**Q：有哪些创建线程的方式？**

**A**：ArkTS中创建线程的方式有以下几种：

- 在ArkTS中，使用Worker创建线程。Worker线程与主线程相互独立，但不能直接操作UI，最多创建64个Worker线程。
- 在ArkTS中使用任务池创建线程任务。
- 通过NAPI机制，在C代码中使用标准的线程API创建线程。

---
title: "TaskPool在任务执行过程中如何跟主线程进行通信？如何操作同一块内存变量"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkts-40
fileName: faqs-arkts-40
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > ArkTS语言 > ArkTS线程模型和并发"
updated: "2026-10-27 03:20:28"
---
# TaskPool在任务执行过程中如何跟主线程进行通信？如何操作同一块内存变量

TaskPool的任务通过sendData接口触发主线程的onReceiveData回调，目前不支持主线程向子线程通信。

多个线程可以通过SharedArrayBuffer操作同一块内存。

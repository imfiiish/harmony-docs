---
title: "JS线程通过napi创建的C++线程的处理结果，如何返回JS线程"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkts-30
fileName: faqs-arkts-30
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > ArkTS语言 > ArkTS线程模型和并发"
updated: "2026-10-27 03:20:24"
---
# JS线程通过napi创建的C++线程的处理结果，如何返回JS线程

使用napi_create_threadsafe_function在JS线程创建可被任意线程调用的函数，在C++线程调用napi_call_threadsafe_function将结果回调给主线程。

**参考链接**

[使用Node-API接口进行线程安全开发](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/use-napi-thread-safety)

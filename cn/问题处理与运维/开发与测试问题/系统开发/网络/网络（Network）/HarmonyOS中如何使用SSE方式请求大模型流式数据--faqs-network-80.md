---
title: "HarmonyOS中如何使用SSE方式请求大模型流式数据"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-network-80
fileName: faqs-network-80
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 系统开发 > 网络 > 网络（Network）"
updated: "2026-10-27 03:22:27"
---
# HarmonyOS中如何使用SSE方式请求大模型流式数据

#### 问题现象

HarmonyOS中如何使用SSE方式请求大模型流式数据？要求如下：

- 使用SSE方式请求。
- 请求类型为POST类型。

#### 解决方案

可以使用官方提供的[EventSource](https://gitcode.com/openharmony-tpc/openharmony_tpc_samples/tree/master/eventsource)三方库实现。

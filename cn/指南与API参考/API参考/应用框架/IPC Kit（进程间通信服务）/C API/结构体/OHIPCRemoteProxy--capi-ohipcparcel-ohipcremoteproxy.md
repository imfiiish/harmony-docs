---
title: "OHIPCRemoteProxy"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-ohipcparcel-ohipcremoteproxy
fileName: capi-ohipcparcel-ohipcremoteproxy
lang: cn
section: "指南与API参考 > API参考 > 应用框架 > IPC Kit（进程间通信服务） > C API > 结构体"
updated: "2026-11-30 07:19:40"
---
# OHIPCRemoteProxy

```
typedef struct OHIPCRemoteProxy OHIPCRemoteProxy
```

#### 概述

IPC（进程间通信）远端代理对象，用于在客户端代理远端服务的能力，实现跨进程通信。该对象封装了远端服务的引用，支持向远端服务发送请求和接收响应。适用于需要跨进程调用服务能力的场景，例如跨进程服务调用、系统服务访问、跨应用数据共享等典型应用。使用该对象可以简化跨进程通信的实现，提高开发效率。

**系统能力：** SystemCapability.Communication.IPC.Core

**起始版本：** 12

**相关模块：** [OHIPCParcel](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-ohipcparcel)

**所在头文件：** [ipc_cparcel.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-ipc-cparcel-h)

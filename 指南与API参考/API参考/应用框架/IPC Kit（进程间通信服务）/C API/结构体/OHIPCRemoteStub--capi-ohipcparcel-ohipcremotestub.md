---
title: "OHIPCRemoteStub"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-ohipcparcel-ohipcremotestub
fileName: capi-ohipcparcel-ohipcremotestub
lang: cn
section: "指南与API参考 > API参考 > 应用框架 > IPC Kit（进程间通信服务） > C API > 结构体"
updated: "2026-11-30 07:19:57"
---
# OHIPCRemoteStub

```
typedef struct OHIPCRemoteStub OHIPCRemoteStub
```

#### 概述

IPC远端服务对象。该结构体用于在服务端表示一个远端服务，作为IPC通信中的服务端实体，处理客户端的请求并实现跨进程通信。OHIPCRemoteStub是IPC Kit提供的核心结构体，使用OHIPCRemoteStub可以简化IPC服务开发流程，提供统一的请求处理机制，帮助开发者快速实现跨进程通信能力。

**系统能力：** SystemCapability.Communication.IPC.Core

**起始版本：** 12

**相关模块：** [OHIPCParcel](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-ohipcparcel)

**所在头文件：** [ipc_cparcel.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-ipc-cparcel-h)

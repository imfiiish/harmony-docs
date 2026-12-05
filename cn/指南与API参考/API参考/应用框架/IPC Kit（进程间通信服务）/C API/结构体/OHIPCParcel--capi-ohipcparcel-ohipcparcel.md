---
title: "OHIPCParcel"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-ohipcparcel-ohipcparcel
fileName: capi-ohipcparcel-ohipcparcel
lang: cn
section: "指南与API参考 > API参考 > 应用框架 > IPC Kit（进程间通信服务） > C API > 结构体"
updated: "2026-11-30 07:18:51"
---
# OHIPCParcel

```
typedef struct OHIPCParcel OHIPCParcel
```

#### 概述

IPC序列化对象，用于在跨进程通信中序列化和反序列化数据。该对象需要通过相关函数创建和销毁，开发者需要遵循对象的生命周期管理规范，正确管理内存资源。

**系统能力：** SystemCapability.Communication.IPC.Core

**起始版本：** 12

**相关模块：** [OHIPCParcel](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-ohipcparcel)

**所在头文件：** [ipc_cparcel.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-ipc-cparcel-h)

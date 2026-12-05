---
title: "OHIPCDeathRecipient"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-ohipcremoteobject-ohipcdeathrecipient
fileName: capi-ohipcremoteobject-ohipcdeathrecipient
lang: cn
section: "指南与API参考 > API参考 > 应用框架 > IPC Kit（进程间通信服务） > C API > 结构体"
updated: "2026-11-30 07:20:15"
---
# OHIPCDeathRecipient

```
typedef struct OHIPCDeathRecipient OHIPCDeathRecipient
```

#### 概述

IPC死亡通知对象，用于监听IPC远程对象的死亡事件。创建OHIPCDeathRecipient对象后，必须注册到[OHIPCRemoteObject](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-ohipcremoteobject)对象才能生效；若未注册，将无法监听死亡事件。当远程进程意外终止或主动销毁时，注册了死亡监听的本地进程将收到死亡通知回调，从而及时释放相关资源或进行错误处理。

**系统能力：** SystemCapability.Communication.IPC.Core

**起始版本：** 12

**相关模块：** [OHIPCRemoteObject](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-ohipcremoteobject)

**所在头文件：** [ipc_cremote_object.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-ipc-cremote-object-h)

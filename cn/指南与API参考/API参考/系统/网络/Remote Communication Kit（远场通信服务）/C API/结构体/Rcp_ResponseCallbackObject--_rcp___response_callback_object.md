---
title: "Rcp_ResponseCallbackObject"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_rcp___response_callback_object
fileName: _rcp___response_callback_object
lang: cn
section: "指南与API参考 > API参考 > 系统 > 网络 > Remote Communication Kit（远场通信服务） > C API > 结构体"
updated: "2026-11-30 07:26:37"
---
# Rcp_ResponseCallbackObject

#### 概述

响应回调结构体。

**起始版本：** 5.0.0(12)

**相关模块：** [RemoteCommunication](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/remote-communication-overview)

**所在头文件：** [rcp.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/rcp_8h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| [Rcp_ResponseCallback](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/remote-communication-overview#rcp_responsecallback) [callback](#callback) | 响应回调函数。 |
| void * [usrCtx](#usrctx) | 用户上下文。 |

#### 结构体成员变量说明

#### callback

```
Rcp_ResponseCallback Rcp_ResponseCallbackObject::callback
```

**描述**

响应回调函数。

#### usrCtx

```
void* Rcp_ResponseCallbackObject::usrCtx
```

**描述**

用户上下文。

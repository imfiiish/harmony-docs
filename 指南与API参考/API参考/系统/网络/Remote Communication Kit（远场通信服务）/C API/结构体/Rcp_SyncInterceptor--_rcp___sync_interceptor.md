---
title: "Rcp_SyncInterceptor"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_rcp___sync_interceptor
fileName: _rcp___sync_interceptor
lang: cn
section: "指南与API参考 > API参考 > 系统 > 网络 > Remote Communication Kit（远场通信服务） > C API > 结构体"
updated: "2026-11-30 07:26:37"
---
# Rcp_SyncInterceptor

#### 概述

同步拦截器。

**起始版本：** 5.0.0(12)

**相关模块：** [RemoteCommunication](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/remote-communication-overview)

**所在头文件：** [rcp.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/rcp_8h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| [Rcp_Response](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_rcp___response) *(* [intercept](#intercept) )([Rcp_Request](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_rcp___request) *request, const [Rcp_SyncRequestHandler](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/remote-communication-overview#rcp_syncrequesthandler) *next, uint32_t *errCode) | 指向同步拦截器函数的指针。用户若需要使用拦截器，需实现该函数。 |

#### 结构体成员变量说明

#### intercept

```
Rcp_Response*(* Rcp_SyncInterceptor::intercept) (Rcp_Request *request, const Rcp_SyncRequestHandler *next, uint32_t *errCode)
```

**描述**

指向同步拦截器函数的指针。用户若需要使用拦截器，需实现该函数。

**起始版本：** 5.0.0(12)

**参数:**

| 名称 | 描述 |
| --- | --- |
| request | 指向[Rcp_Request](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_rcp___request)的指针。 |
| next | 指向下一个同步处理器的指针[Rcp_SyncRequestHandler](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/remote-communication-overview#rcp_syncrequesthandler)。 |
| errCode | 表示拦截器的返回值。 |

**返回：**

Rcp_Response* 返回的响应。

---
title: "Rcp_SyncInterceptorArray"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_rcp___sync_interceptor_array
fileName: _rcp___sync_interceptor_array
lang: cn
section: "指南与API参考 > API参考 > 系统 > 网络 > Remote Communication Kit（远场通信服务） > C API > 结构体"
updated: "2026-11-30 07:26:37"
---
# Rcp_SyncInterceptorArray

#### 概述

同步拦截器数组。

**起始版本：** 5.0.0(12)

**相关模块：** [RemoteCommunication](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/remote-communication-overview)

**所在头文件：** [rcp.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/rcp_8h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| [Rcp_SyncInterceptor](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_rcp___sync_interceptor) * [interceptors](#interceptors) | 同步拦截器数组。 [Rcp_SyncInterceptor](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_rcp___sync_interceptor)[]。 |
| int [size](#size) | 数组大小。 |

#### 结构体成员变量说明

#### interceptors

```
Rcp_SyncInterceptor* Rcp_SyncInterceptorArray::interceptors
```

**描述**

同步拦截器数组。 [Rcp_SyncInterceptor](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_rcp___sync_interceptor)[]。

#### size

```
int Rcp_SyncInterceptorArray::size
```

**描述**

数组大小。

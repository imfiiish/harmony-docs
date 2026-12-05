---
title: "Rcp_InterceptorArray"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_rcp___interceptor_array
fileName: _rcp___interceptor_array
lang: cn
section: "指南与API参考 > API参考 > 系统 > 网络 > Remote Communication Kit（远场通信服务） > C API > 结构体"
updated: "2026-11-30 07:26:36"
---
# Rcp_InterceptorArray

#### 概述

异步拦截器数组。

**起始版本：** 5.0.0(12)

**相关模块：** [RemoteCommunication](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/remote-communication-overview)

**所在头文件：** [rcp.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/rcp_8h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| [Rcp_Interceptor](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_rcp___interceptor) * [interceptors](#interceptors) | 异步拦截器数组。 [Rcp_Interceptor](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_rcp___interceptor)[]。 |
| int [size](#size) | 数组大小。 |

#### 结构体成员变量说明

#### interceptors

```
Rcp_Interceptor* Rcp_InterceptorArray::interceptors
```

**描述**

异步拦截器数组。 [Rcp_Interceptor](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_rcp___interceptor)[]。

#### size

```
int Rcp_InterceptorArray::size
```

**描述**

数组大小。

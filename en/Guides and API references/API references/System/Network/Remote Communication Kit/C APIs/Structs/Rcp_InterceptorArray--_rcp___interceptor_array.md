---
title: "Rcp_InterceptorArray"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___interceptor_array
fileName: _rcp___interceptor_array
lang: en
section: "Guides and API references > API references > System > Network > Remote Communication Kit > C APIs > Structs"
updated: "2026-12-02 12:02:42"
---
# Rcp_InterceptorArray

#### Overview

Asynchronous interceptor array.

**Since:** 5.0.0(12)

**Related module:** [RemoteCommunication](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-overview)

**Header file:** [rcp.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/rcp_8h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [Rcp_Interceptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___interceptor) * [interceptors](#interceptors) | Asynchronous interceptor array. [Rcp_Interceptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___interceptor)[]. |
| int [size](#size) | Array size. |

#### Struct Member Variable Description

#### interceptors

```
Rcp_Interceptor* Rcp_InterceptorArray::interceptors
```

**Description**

Asynchronous interceptor array. [Rcp_Interceptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___interceptor)[].

#### size

```
int Rcp_InterceptorArray::size
```

**Description**

Array size.

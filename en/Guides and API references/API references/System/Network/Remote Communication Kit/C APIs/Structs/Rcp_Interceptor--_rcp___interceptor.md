---
title: "Rcp_Interceptor"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___interceptor
fileName: _rcp___interceptor
lang: en
section: "Guides and API references > API references > System > Network > Remote Communication Kit > C APIs > Structs"
updated: "2026-12-02 12:02:41"
---
# Rcp_Interceptor

#### Overview

Asynchronous interceptor.

**Since:** 5.0.0(12)

**Related module:** [RemoteCommunication](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-overview)

**Header file:** [rcp.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/rcp_8h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| uint32_t(* [intercept](#intercept) )([Rcp_Request](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___request) *request, const [Rcp_RequestHandler](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-overview#rcp_requesthandler) *next, const [Rcp_ResponseCallbackObject](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___response_callback_object) *responseCallback) | Pointer to the asynchronous interceptor function. To use an interceptor, you need to implement this function. |

#### Struct Member Variable Description

#### intercept

```
uint32_t(* Rcp_Interceptor::intercept) (Rcp_Request *request, const Rcp_RequestHandler *next, const Rcp_ResponseCallbackObject *responseCallback)
```

**Description**

Pointer to the asynchronous interceptor function. To use an interceptor, you need to implement this function.

**Since:** 5.0.0(12)

**Parameters:**

| Name | Description |
| --- | --- |
| request | Pointer to [Rcp_Request](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___request). |
| next | Pointer to the next asynchronous processor [Rcp_RequestHandler](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-overview#rcp_requesthandler). |
| responseCallback | Pointer to [Rcp_ResponseCallbackObject](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___response_callback_object). |

**Returns:**

Return value of the interceptor, of the uint32_t type.

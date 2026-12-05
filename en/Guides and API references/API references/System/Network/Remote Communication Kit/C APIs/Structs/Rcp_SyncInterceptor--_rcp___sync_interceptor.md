---
title: "Rcp_SyncInterceptor"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___sync_interceptor
fileName: _rcp___sync_interceptor
lang: en
section: "Guides and API references > API references > System > Network > Remote Communication Kit > C APIs > Structs"
updated: "2026-12-02 12:02:42"
---
# Rcp_SyncInterceptor

#### Overview

Synchronous interceptor.

**Since:** 5.0.0(12)

**Related module:** [RemoteCommunication](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-overview)

**Header file:** [rcp.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/rcp_8h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [Rcp_Response](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___response) *(* [intercept](#intercept) )([Rcp_Request](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___request) *request, const [Rcp_SyncRequestHandler](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-overview#rcp_syncrequesthandler) *next, uint32_t *errCode) | Pointer to the synchronous interceptor function. To use an interceptor, you need to implement this function. |

#### Struct Member Variable Description

#### intercept

```
Rcp_Response*(* Rcp_SyncInterceptor::intercept) (Rcp_Request *request, const Rcp_SyncRequestHandler *next, uint32_t *errCode)
```

**Description**

Pointer to the synchronous interceptor function. To use an interceptor, you need to implement this function.

**Since:** 5.0.0(12)

**Parameters:**

| Name | Description |
| --- | --- |
| request | Pointer to [Rcp_Request](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___request). |
| next | Pointer to the next synchronous handler [Rcp_SyncRequestHandler](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-overview#rcp_syncrequesthandler). |
| errCode | Return value of the interceptor. |

**Returns:**

**Rcp_Response**: pointer to the response.

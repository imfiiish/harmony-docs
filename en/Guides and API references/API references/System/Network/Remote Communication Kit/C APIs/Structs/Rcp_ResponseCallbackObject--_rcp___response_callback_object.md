---
title: "Rcp_ResponseCallbackObject"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___response_callback_object
fileName: _rcp___response_callback_object
lang: en
section: "Guides and API references > API references > System > Network > Remote Communication Kit > C APIs > Structs"
updated: "2026-12-02 12:02:42"
---
# Rcp_ResponseCallbackObject

#### Overview

Response callback struct.

**Since:** 5.0.0(12)

**Related module:** [RemoteCommunication](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-overview)

**Header file:** [rcp.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/rcp_8h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [Rcp_ResponseCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-overview#rcp_responsecallback) [callback](#callback) | Response callback function. |
| void * [usrCtx](#usrctx) | User context. |

#### Struct Member Variable Description

#### callback

```
Rcp_ResponseCallback Rcp_ResponseCallbackObject::callback
```

**Description**

Response callback function.

#### usrCtx

```
void* Rcp_ResponseCallbackObject::usrCtx
```

**Description**

User context.

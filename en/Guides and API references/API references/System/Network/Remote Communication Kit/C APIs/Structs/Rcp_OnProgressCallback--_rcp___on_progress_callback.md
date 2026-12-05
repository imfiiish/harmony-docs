---
title: "Rcp_OnProgressCallback"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___on_progress_callback
fileName: _rcp___on_progress_callback
lang: en
section: "Guides and API references > API references > System > Network > Remote Communication Kit > C APIs > Structs"
updated: "2026-12-02 12:02:42"
---
# Rcp_OnProgressCallback

#### Overview

Callback triggered upon data transmission events, which is configured in [Rcp_EventsHandler](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___events_handler).

**Since:** 5.0.0(12)

**Related module:** [RemoteCommunication](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-overview)

**Header file:** [rcp.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/rcp_8h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [Rcp_OnProgressCallbackFunc](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-overview#rcp_onprogresscallbackfunc) [callback](#callback) | Callback function triggered during data transmission. |
| void * [usrObject](#usrobject) | Custom object, which is used in the callback function. |

#### Struct Member Variable Description

#### callback

```
Rcp_OnProgressCallbackFunc Rcp_OnProgressCallback::callback
```

**Description**

Callback function triggered during data transmission.

#### usrObject

```
void* Rcp_OnProgressCallback::usrObject
```

**Description**

Custom object, which is used in the callback function.

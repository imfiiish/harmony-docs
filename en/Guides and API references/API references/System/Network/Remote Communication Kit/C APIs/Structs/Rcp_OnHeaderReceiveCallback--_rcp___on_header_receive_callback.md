---
title: "Rcp_OnHeaderReceiveCallback"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___on_header_receive_callback
fileName: _rcp___on_header_receive_callback
lang: en
section: "Guides and API references > API references > System > Network > Remote Communication Kit > C APIs > Structs"
updated: "2026-12-02 12:02:42"
---
# Rcp_OnHeaderReceiveCallback

#### Overview

Callback triggered upon header receiving events, which is configured in [Rcp_EventsHandler](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___events_handler).

**Since:** 5.0.0(12)

**Related module:** [RemoteCommunication](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-overview)

**Header file:** [rcp.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/rcp_8h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [Rcp_OnHeaderReceiveCallbackFunc](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-overview#rcp_onheaderreceivecallbackfunc) [callback](#callback) | Callback function triggered when a header is received. |
| void * [usrObject](#usrobject) | Custom object, which is used in the callback function. |

#### Struct Member Variable Description

#### callback

```
Rcp_OnHeaderReceiveCallbackFunc Rcp_OnHeaderReceiveCallback::callback
```

**Description**

Callback function triggered when a header is received.

#### usrObject

```
void* Rcp_OnHeaderReceiveCallback::usrObject
```

**Description**

Custom object, which is used in the callback function.

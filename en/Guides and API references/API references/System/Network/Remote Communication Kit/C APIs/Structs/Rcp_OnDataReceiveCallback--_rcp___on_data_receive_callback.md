---
title: "Rcp_OnDataReceiveCallback"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___on_data_receive_callback
fileName: _rcp___on_data_receive_callback
lang: en
section: "Guides and API references > API references > System > Network > Remote Communication Kit > C APIs > Structs"
updated: "2026-12-02 12:02:42"
---
# Rcp_OnDataReceiveCallback

#### Overview

Callback triggered upon data receiving events, which is configured in [Rcp_EventsHandler](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___events_handler).

**Since:** 5.0.0(12)

**Related module:** [RemoteCommunication](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-overview)

**Header file:** [rcp.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/rcp_8h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [Rcp_OnDataReceiveCallbackFunc](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-overview#rcp_ondatareceivecallbackfunc) [callback](#callback) | Data receiving callback function. |
| void * [usrObject](#usrobject) | Custom object, which is used in the callback function. |

#### Struct Member Variable Description

#### callback

```
Rcp_OnDataReceiveCallbackFunc Rcp_OnDataReceiveCallback::callback
```

**Description**

Data receiving callback function.

#### usrObject

```
void* Rcp_OnDataReceiveCallback::usrObject
```

**Description**

Custom object, which is used in the callback function.

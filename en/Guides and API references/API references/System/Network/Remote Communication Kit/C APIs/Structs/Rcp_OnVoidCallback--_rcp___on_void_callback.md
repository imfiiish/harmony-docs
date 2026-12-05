---
title: "Rcp_OnVoidCallback"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___on_void_callback
fileName: _rcp___on_void_callback
lang: en
section: "Guides and API references > API references > System > Network > Remote Communication Kit > C APIs > Structs"
updated: "2026-12-02 12:02:42"
---
# Rcp_OnVoidCallback

#### Overview

Callback triggered upon transmigration ending or cancellation events, which is configured in [Rcp_EventsHandler](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___events_handler).

**Since:** 5.0.0(12)

**Related module:** [RemoteCommunication](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-overview)

**Header file:** [rcp.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/rcp_8h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [Rcp_OnVoidCallbackFunc](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-overview#rcp_onvoidcallbackfunc) [callback](#callback) | DataEnd or Canceled event callback function. |
| void * [usrObject](#usrobject) | Custom object, which is used in the callback function. |

#### Struct Member Variable Description

#### callback

```
Rcp_OnVoidCallbackFunc Rcp_OnVoidCallback::callback
```

**Description**

DataEnd or Canceled event callback function.

#### usrObject

```
void* Rcp_OnVoidCallback::usrObject
```

**Description**

Custom object, which is used in the callback function.

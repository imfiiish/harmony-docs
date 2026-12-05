---
title: "Rcp_OnStatusCodeReceiveCallback"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___on_status_code_callback
fileName: _rcp___on_status_code_callback
lang: en
section: "Guides and API references > API references > System > Network > Remote Communication Kit > C APIs > Structs"
updated: "2026-12-02 12:02:42"
---
# Rcp_OnStatusCodeReceiveCallback

#### Overview

Callback function for receiving a response status code. You can call [HMS_Rcp_SetRequestOnStatusCodeReceiveCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-overview#hms_rcp_setrequestonstatuscodereceivecallback) to set the callback function for a request.

**Since:** 6.0.1(21)

**Related module:** [RemoteCommunication](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-overview)

**Header file:** [rcp.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/rcp_8h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [Rcp_OnStatusCodeReceiveCallbackFunc](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-overview#rcp_onstatuscodereceivecallbackfunc) [callback](#callback) | Callback function used to receive a response status code during a request. |
| void *[usrObject](#usrobject) | Custom object, which is used in the callback function. |

#### Struct Member Variable Description

#### callback

```
Rcp_OnStatusCodeReceiveCallbackFunc Rcp_OnStatusCodeReceiveCallback::callback
```

**Description**

Callback function for receiving a response status code.

#### usrObject

```
void* Rcp_OnStatusCodeReceiveCallback::usrObject
```

**Description**

Custom object, which is used in the callback function.

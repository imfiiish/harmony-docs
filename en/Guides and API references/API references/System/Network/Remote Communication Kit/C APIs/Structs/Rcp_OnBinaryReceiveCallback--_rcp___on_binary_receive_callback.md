---
title: "Rcp_OnBinaryReceiveCallback"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___on_binary_receive_callback
fileName: _rcp___on_binary_receive_callback
lang: en
section: "Guides and API references > API references > System > Network > Remote Communication Kit > C APIs > Structs"
updated: "2026-12-02 12:02:42"
---
# Rcp_OnBinaryReceiveCallback

#### Overview

Callback function for receiving binary data in a response. You can call [HMS_Rcp_SetRequestOnBinaryDataRecvCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-overview#hms_rcp_setrequestonbinarydatarecvcallback) to set the callback function for a request.

**Since:** 5.0.1(13)

**Related module:** [RemoteCommunication](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-overview)

**Header file:** [rcp.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/rcp_8h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [Rcp_OnBinaryReceiveCallbackFunc](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-overview#rcp_onbinaryreceivecallbackfunc) [callback](#callback) | Callback function for receiving binary data upon a request. |
| void *[usrObject](#usrobject) | Custom object, which is used in the callback function. |

#### Struct Member Variable Description

#### callback

```
Rcp_OnBinaryReceiveCallbackFunc Rcp_OnBinaryReceiveCallback::callback
```

**Description**

Callback function for receiving binary data.

#### usrObject

```
void* Rcp_OnBinaryReceiveCallback::usrObject
```

**Description**

Custom object, which is used in the callback function.

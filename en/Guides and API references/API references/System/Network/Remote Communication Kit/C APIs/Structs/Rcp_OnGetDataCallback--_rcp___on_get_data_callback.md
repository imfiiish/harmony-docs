---
title: "Rcp_OnGetDataCallback"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___on_get_data_callback
fileName: _rcp___on_get_data_callback
lang: en
section: "Guides and API references > API references > System > Network > Remote Communication Kit > C APIs > Structs"
updated: "2026-12-02 12:02:42"
---
# Rcp_OnGetDataCallback

#### Overview

Callback used to obtain data. You can call [HMS_Rcp_SetRequestGetDataCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-overview#hms_rcp_setrequestgetdatacallback) to set the callback function for a request.

**Since:** 26.0.0

**Related module:** [RemoteCommunication](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-overview)

**Header file:** [rcp.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/rcp_8h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [Rcp_GetDataCallbackFunc](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-overview#rcp_ongetdatacallback) [callback](#callback) | Callback function used to obtain data during the request. |
| void *[userObject](#userobject) | Custom object, which is used in the callback function. |

#### Struct Member Variable Description

#### callback

```
Rcp_GetDataCallbackFunc Rcp_OnGetDataCallback::callback
```

**Description**

Callback function used to obtain data.

#### userObject

```
void* Rcp_OnGetDataCallback::userObject
```

**Description**

Custom object, which is used in the callback function.

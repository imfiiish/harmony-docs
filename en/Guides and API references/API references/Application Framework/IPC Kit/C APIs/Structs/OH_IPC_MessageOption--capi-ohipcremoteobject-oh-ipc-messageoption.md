---
title: "OH_IPC_MessageOption"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohipcremoteobject-oh-ipc-messageoption
fileName: capi-ohipcremoteobject-oh-ipc-messageoption
lang: en
section: "Guides and API references > API references > Application Framework > IPC Kit > C APIs > Structs"
updated: "2026-12-02 11:56:39"
---
# OH_IPC_MessageOption

```
typedef struct {...} OH_IPC_MessageOption
```

#### Overview

Defines IPC message options, which are used to configure request parameters during IPC communication.

**System capability**: SystemCapability.Communication.IPC.Core

**Since**: 12

**Related module**: [OHIPCRemoteObject](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohipcremoteobject)

**Header file**: [ipc_cremote_object.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ipc-cremote-object-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [OH_IPC_RequestMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ipc-cremote-object-h#oh_ipc_requestmode) mode | Message request mode, which specifies the request method for IPC messages. You can select the synchronous mode or asynchronous mode. The synchronous mode is suitable for scenarios where you need to wait for the return result, while the asynchronous mode is suitable for scenarios where you do not need to wait for the result. When the synchronous mode is set, the call blocks the current thread to wait for the return result. When the asynchronous mode is set, the call returns immediately without waiting for the result. In C language, this member must be explicitly initialized. It is advised to initialize it to the synchronous mode (when a return result is required) or the asynchronous mode (when no return result is required). |
| uint32_t timeout | Parameter reserved for RPC. In RPC communication, you can set the timeout interval (in seconds). This parameter is invalid for IPC communication and can be ignored when IPC is used. The value range is [0, 4294967295]. In RPC scenarios, you are advised to set a proper timeout interval based on service requirements to avoid long-time blocking. If the timeout interval expires, the RPC call fails and a timeout error is returned. This member must be explicitly initialized in the C language. The recommended initial value is 0. |
| void* reserved | Reserved parameter. NULL must be passed. Passing a non-null pointer may cause the API call to fail or result in undefined behavior. |

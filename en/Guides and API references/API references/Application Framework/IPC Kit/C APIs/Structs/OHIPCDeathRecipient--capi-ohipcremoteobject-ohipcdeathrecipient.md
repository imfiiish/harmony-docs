---
title: "OHIPCDeathRecipient"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohipcremoteobject-ohipcdeathrecipient
fileName: capi-ohipcremoteobject-ohipcdeathrecipient
lang: en
section: "Guides and API references > API references > Application Framework > IPC Kit > C APIs > Structs"
updated: "2026-12-02 11:57:19"
---
# OHIPCDeathRecipient

```
typedef struct OHIPCDeathRecipient OHIPCDeathRecipient
```

#### Overview

Defines the IPC death notification object, which is used to listen for the death event of a remote IPC object. After an **OHIPCDeathRecipient** object is created, it must be registered with the [OHIPCRemoteObject](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohipcremoteobject) object to take effect. If it is not registered, death events cannot be listened for. When a remote process terminates unexpectedly or is destroyed, the local process that has registered the death listener will receive a death notification callback. This allows the local process to release related resources or handle errors in a timely manner.

**System capability**: SystemCapability.Communication.IPC.Core

**Since**: 12

**Related module**: [OHIPCRemoteObject](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohipcremoteobject)

**Header file**: [ipc_cremote_object.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ipc-cremote-object-h)

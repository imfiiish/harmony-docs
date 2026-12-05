---
title: "OHIPCRemoteStub"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohipcparcel-ohipcremotestub
fileName: capi-ohipcparcel-ohipcremotestub
lang: en
section: "Guides and API references > API references > Application Framework > IPC Kit > C APIs > Structs"
updated: "2026-12-02 11:57:10"
---
# OHIPCRemoteStub

```
typedef struct OHIPCRemoteStub OHIPCRemoteStub
```

#### Overview

Defines an IPC remote service object. This struct is used to represent a remote service on the server. As the server entity in IPC, it processes requests from the client and implements cross-process communication. **OHIPCRemoteStub** is a core struct provided by IPC Kit. It simplifies the IPC service development process and provides a unified request processing mechanism, helping you quickly implement cross-process communication capabilities.

**System capability:** SystemCapability.Communication.IPC.Core

**Since**: 12

**Related module**: [OHIPCParcel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohipcparcel)

**Header file**: [ipc_cparcel.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ipc-cparcel-h)

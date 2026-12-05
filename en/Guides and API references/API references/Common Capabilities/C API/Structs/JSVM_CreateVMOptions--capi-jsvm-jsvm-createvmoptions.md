---
title: "JSVM_CreateVMOptions"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-jsvm-jsvm-createvmoptions
fileName: capi-jsvm-jsvm-createvmoptions
lang: en
section: "Guides and API references > API references > Common Capabilities > C API > Structs"
updated: "2026-12-02 11:53:38"
---
# JSVM_CreateVMOptions

```
typedef struct {...} JSVM_CreateVMOptions
```

#### Overview

Defines options for creating a JavaScript VM.

**Use scenario**: Scenarios where an app needs to customize the memory configuration of a JavaScript VM, needs to use the snapshot feature to accelerate VM startup, or has special requirements on VM memory usage in embedded or resource-constrained environments.

**System capability:** SystemCapability.ArkCompiler.JSVM

**Since**: 11

**Related module**: [JSVM](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-jsvm)

**Header file**: [jsvm_types.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-jsvm-types-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| size_t maxOldGenerationSize | Maximum size of the old-generation memory. |
| size_t maxYoungGenerationSize | Maximum size of the young-generation memory. |
| size_t initialOldGenerationSize | Initial size of the old-generation memory. |
| size_t initialYoungGenerationSize | Initial size of the young-generation memory. |
| const char* snapshotBlobData | Startup snapshot data. |
| size_t snapshotBlobSize | Size of the startup snapshot data. |
| bool isForSnapshotting | Whether the VM is used for snapshotting. If the value is **true**, VM is used for snapshotting. If the value is **false**, VM is not used for snapshotting. |

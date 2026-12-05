---
title: "JSVM_VMInfo"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-jsvm-jsvm-vminfo
fileName: capi-jsvm-jsvm-vminfo
lang: en
section: "Guides and API references > API references > Common Capabilities > C API > Structs"
updated: "2026-12-02 11:53:38"
---
# JSVM_VMInfo

```
typedef struct {...} JSVM_VMInfo
```

#### Overview

Defines the JavaScript VM information.

**System capability:** SystemCapability.ArkCompiler.JSVM

**Since**: 11

**Related module**: [JSVM](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-jsvm)

**Header file**: [jsvm_types.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-jsvm-types-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| uint32_t apiVersion | The latest API version supported by the VM. |
| const char* engine | Name of the engine that implements the VM. |
| const char* version | VM version. |
| uint32_t cachedDataVersionTag | Cache data version tag. |

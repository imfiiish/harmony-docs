---
title: "JSVM_Env__*"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-jsvm-jsvm-env--8h
fileName: capi-jsvm-jsvm-env--8h
lang: en
section: "Guides and API references > API references > Common Capabilities > C API > Structs"
updated: "2026-12-02 11:53:38"
---
# JSVM_Env__*

```
typedef struct JSVM_Env__* JSVM_Env
```

#### Overview

Defines the context of a specific VM state. It needs to be passed as a parameter when the native function is called and passed to any subsequent JSVM-API nested call.

**Usage scenario**: Used to save and pass the VM state when JSVM-API is called in a Native module, and to distinguish different VM environment instances in a multi-instance environment.

**Features**: Provides state isolation at the VM instance level and supports state passing across function calls.

**Problem solved**: Solves the state management problem when Native code interacts with the JavaScript engine, and supports state isolation among multiple VM instances.

**System capability:** SystemCapability.ArkCompiler.JSVM

**Since**: 11

**Related module**: [JSVM](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-jsvm)

**Header file**: [jsvm_types.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-jsvm-types-h)

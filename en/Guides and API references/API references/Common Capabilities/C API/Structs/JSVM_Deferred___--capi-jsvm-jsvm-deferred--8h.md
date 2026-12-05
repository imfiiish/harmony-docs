---
title: "JSVM_Deferred__*"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-jsvm-jsvm-deferred--8h
fileName: capi-jsvm-jsvm-deferred--8h
lang: en
section: "Guides and API references > API references > Common Capabilities > C API > Structs"
updated: "2026-12-02 11:53:38"
---
# JSVM_Deferred__*

```
typedef struct JSVM_Deferred__* JSVM_Deferred
```

#### Overview

Defines the deferred object.

**Usage scenario**: When a Promise object needs to be created in a JSVM native module and the result of an asynchronous operation needs to be processed in a deferred manner, this type is used in scenarios where the timing of resolving or rejecting the Promise must be manually controlled on the native layer, so that the result of the asynchronous operation on the native layer is encapsulated as a Promise and returned to the JavaScript layer.

**System capability:** SystemCapability.ArkCompiler.JSVM

**Since**: 11

**Related module**: [JSVM](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-jsvm)

**Header file**: [jsvm_types.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-jsvm-types-h)

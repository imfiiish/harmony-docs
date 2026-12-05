---
title: "JSVM_Ref__*"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-jsvm-jsvm-ref--8h
fileName: capi-jsvm-jsvm-ref--8h
lang: en
section: "Guides and API references > API references > Common Capabilities > C API > Structs"
updated: "2026-12-02 11:53:38"
---
# JSVM_Ref__*

```
typedef struct JSVM_Ref__* JSVM_Ref
```

#### Overview

Defines the reference to the JavaScript value.

**Use scenario**: Used when a reference to a JavaScript object needs to be held in Native and JavaScript interaction scenarios.

**Features**: Provides a stable reference to a JavaScript value to prevent it from being garbage collected. Supports passing JavaScript values across functions and scopes.

**System capability:** SystemCapability.ArkCompiler.JSVM

**Since**: 11

**Related module**: [JSVM](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-jsvm)

**Header file**: [jsvm_types.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-jsvm-types-h)

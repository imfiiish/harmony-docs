---
title: "JSVM_EscapableHandleScope__*"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-jsvm-jsvm-escapablehandlescope--8h
fileName: capi-jsvm-jsvm-escapablehandlescope--8h
lang: en
section: "Guides and API references > API references > Common Capabilities > C API > Structs"
updated: "2026-12-02 11:53:38"
---
# JSVM_EscapableHandleScope__*

```
typedef struct JSVM_EscapableHandleScope__* JSVM_EscapableHandleScope
```

#### Overview

Defines a special type of handle scope, which is used to return the value created in a specific handle scope to the parent scope.

**Usage scenario**: Used when a JS object needs to be created in a child function and returned to the parent function or a higher-level scope. In JSVM API development, it is used in scenarios where a locally created JS value needs to be passed out of the current scope.

**System capability:** SystemCapability.ArkCompiler.JSVM

**Since**: 11

**Related module**: [JSVM](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-jsvm)

**Header file**: [jsvm_types.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-jsvm-types-h)

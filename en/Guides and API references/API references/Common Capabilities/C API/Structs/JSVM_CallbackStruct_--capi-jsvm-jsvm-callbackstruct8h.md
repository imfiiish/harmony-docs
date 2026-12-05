---
title: "JSVM_CallbackStruct*"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-jsvm-jsvm-callbackstruct8h
fileName: capi-jsvm-jsvm-callbackstruct8h
lang: en
section: "Guides and API references > API references > Common Capabilities > C API > Structs"
updated: "2026-12-02 11:53:38"
---
# JSVM_CallbackStruct*

```
typedef JSVM_CallbackStruct* JSVM_Callback
```

#### Overview

Defines the pointer types of the native functions provided by user. These functions are exposed to JavaScript via JSVM-API.

**Usage scenario:** Used when implementing JavaScript-callable functions in the native layer, applicable to JSVM extension development scenarios.

**Problem solved:** Defines a standardized function pointer type to expose C/C++ functions to the JavaScript environment.

**Features:** Provides type-safe function pointer definitions and supports interaction between native and JavaScript.

**System capability:** SystemCapability.ArkCompiler.JSVM

**Since**: 11

**Related module**: [JSVM](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-jsvm)

**Header file**: [jsvm_types.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-jsvm-types-h)

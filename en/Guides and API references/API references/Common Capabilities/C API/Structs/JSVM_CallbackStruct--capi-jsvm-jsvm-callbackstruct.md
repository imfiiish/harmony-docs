---
title: "JSVM_CallbackStruct"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-jsvm-jsvm-callbackstruct
fileName: capi-jsvm-jsvm-callbackstruct
lang: en
section: "Guides and API references > API references > Common Capabilities > C API > Structs"
updated: "2026-12-02 11:53:37"
---
# JSVM_CallbackStruct

```
typedef struct {...} JSVM_CallbackStruct
```

#### Overview

Defines the pointer to the data of the native callbacks provided by the user. These functions are exposed to JavaScript via JSVM-API.

**Use scenario**: Implements functions callable by JavaScript on the native layer, encapsulates C/C++ functions as JavaScript callbacks, and implements bidirectional interaction between native and JavaScript.

**Features**: Supports passing custom data to callback functions, provides a standard callback function signature, and serves as the infrastructure for cross-language invocation.

**System capability:** SystemCapability.ArkCompiler.JSVM

**Since**: 11

**Related module**: [JSVM](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-jsvm)

**Header file**: [jsvm_types.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-jsvm-types-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| void* data | Data of the native callbacks provided by the user. |

#### Member Functions

| Name | Description |
| --- | --- |
| [JSVM_Value(JSVM_CDECL* callback)(JSVM_Env env, JSVM_CallbackInfo info)](#callback) | Pointer to the user-provided native callback function. |

#### Member Function Description

#### callback()

```
JSVM_Value(JSVM_CDECL* callback)(JSVM_Env env, JSVM_CallbackInfo info)
```

**Description**

Defines a pointer to the native callback provided by users.

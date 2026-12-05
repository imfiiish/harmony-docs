---
title: "ArkUI_ContextCallback"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-contextcallback
fileName: capi-arkui-nativemodule-arkui-contextcallback
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > C API > Structs"
updated: "2026-12-02 11:59:11"
---
# ArkUI_ContextCallback

```
typedef struct {...} ArkUI_ContextCallback
```

#### Overview

Defines an event callback type, which is used to define the callback function and its user-defined data. When an API of this type is called to trigger a callback, the callback is invoked and **userData** is passed as a parameter.

**Since**: 12

**Related module**: [ArkUI_NativeModule](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule)

**Header file**: [common_type.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-common-type-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| void* userData | Pointer to the user-defined data, which is passed as a parameter during callback. |

#### Member Functions

| Name | Description |
| --- | --- |
| [void (*callback)(void* userData)](#callback) | Pointer to the callback executed when an event is triggered. The user-defined data pointed to by **userData** is passed when the callback is invoked. |

#### Member Function Description

#### callback()

```
void (*callback)(void* userData)
```

**Description**

Pointer to the callback executed when an event is triggered. This callback does not return any value. When the callback is triggered, the user-defined data pointed to by **userData** is passed as a parameter to execute the custom processing logic. The specific triggering time is defined by the API of this type.

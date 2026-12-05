---
title: "JSVM_PropertyHandler"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-jsvm-jsvm-propertyhandler
fileName: capi-jsvm-jsvm-propertyhandler
lang: en
section: "Guides and API references > API references > Common Capabilities > C API > Structs"
updated: "2026-12-02 11:53:38"
---
# JSVM_PropertyHandler

```
typedef struct {...} JSVM_PropertyHandler
```

#### Overview

Defines the pointer to the callback function triggered when a class is called as a function, and the pointer collection of the callback function triggered when an instance object property is accessed.

**Use scenario:** Used to intercept and customize the function call behavior of an object, and to implement custom logic for property access.

**Features:** Supports triggering a custom callback when an instance object is called as a function, and triggering the corresponding callback function when an instance object property is accessed.

**Problems solved:** Implements the proxy pattern for objects and customizes the function call behavior. Provides an interception mechanism for property access, enhancing code flexibility and extensibility.

**System capability:** SystemCapability.ArkCompiler.JSVM

**Since**: 18

**Related module**: [JSVM](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-jsvm)

**Header file**: [jsvm_types.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-jsvm-types-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [JSVM_PropertyHandlerCfg](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-jsvm-jsvm-propertyhandlerconfigurationstruct8h) propertyHandlerCfg | Callback triggered when an instance object property is accessed. |
| [JSVM_Callback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-jsvm-jsvm-callbackstruct8h) callAsFunctionCallback | Callback triggered when an instance object is called as a function. |

---
title: "JSVM_PropertyDescriptor"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-jsvm-jsvm-propertydescriptor
fileName: capi-jsvm-jsvm-propertydescriptor
lang: en
section: "Guides and API references > API references > Common Capabilities > C API > Structs"
updated: "2026-12-02 11:53:38"
---
# JSVM_PropertyDescriptor

```
typedef struct {...} JSVM_PropertyDescriptor
```

#### Overview

Defines property descriptor.

**System capability:** SystemCapability.ArkCompiler.JSVM

**Since**: 11

**Related module**: [JSVM](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-jsvm)

**Header file**: [jsvm_types.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-jsvm-types-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| const char* utf8name | Property key, which is an optional string in UTF-8 encoding. Either **utf8name** or **name** must be provided for a property. |
| [JSVM_Value](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-jsvm-jsvm-value--8h) name | Optional JSVM value, which points to the JavaScript string or symbol used as the property key. Either **utf8name** or **name** must be provided for a property. |
| [JSVM_Callback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-jsvm-jsvm-callbackstruct8h) method | Method represented using the **value** property of the property descriptor object. |
| [JSVM_Callback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-jsvm-jsvm-callbackstruct8h) getter | Callback used to obtain a property. |
| [JSVM_Callback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-jsvm-jsvm-callbackstruct8h) setter | Callback used to set a property. |
| [JSVM_Value](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-jsvm-jsvm-value--8h) value | Value retrieved by **get** of the data property. |
| [JSVM_PropertyAttributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-jsvm-types-h#jsvm_propertyattributes) attributes | Attributes associated with a specific property. |

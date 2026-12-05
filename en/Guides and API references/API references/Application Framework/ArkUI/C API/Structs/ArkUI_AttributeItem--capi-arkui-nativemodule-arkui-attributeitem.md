---
title: "ArkUI_AttributeItem"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-attributeitem
fileName: capi-arkui-nativemodule-arkui-attributeitem
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > C API > Structs"
updated: "2026-12-02 11:59:11"
---
# ArkUI_AttributeItem

```
typedef struct {...} ArkUI_AttributeItem
```

#### Overview

Defines the [setAttribute](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-nativenodeapi-1#setattribute) function. This is a general input parameter struct. Individual attribute-setting APIs can use appropriate member variables within it to store parameter data of specific types.

**Since**: 12

**Related module**: [ArkUI_NativeModule](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule)

**Header file**: [common_type.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-common-type-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| const [ArkUI_NumberValue](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-numbervalue)* value | Pointer to the numeric array used to store attribute parameters of the numeric type. The array length is specified by **size**. |
| int32_t size | Length of the **value** array, which must be used together with the **value** variable. |
| const char* string | Pointer to the string used to store attribute parameters of the string type. |
| void* object | Pointer to the object data used to store attribute parameters of the object type. |

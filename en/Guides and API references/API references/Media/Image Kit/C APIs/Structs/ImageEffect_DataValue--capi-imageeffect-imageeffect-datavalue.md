---
title: "ImageEffect_DataValue"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-imageeffect-imageeffect-datavalue
fileName: capi-imageeffect-imageeffect-datavalue
lang: en
section: "Guides and API references > API references > Media > Image Kit > C APIs > Structs"
updated: "2026-12-02 11:54:46"
---
# ImageEffect_DataValue

```
typedef union ImageEffect_DataValue {...} ImageEffect_DataValue
```

#### Overview

The union describes the data values.

**Since**: 12

**Related module**: [ImageEffect](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-imageeffect)

**Header file**: [image_effect_filter.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-effect-filter-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| int32_t int32Value | Integer value, corresponding to [EFFECT_DATA_TYPE_INT32](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-effect-filter-h#imageeffect_datatype). |
| float floatValue | Single-precision floating-point value, corresponding to [EFFECT_DATA_TYPE_FLOAT](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-effect-filter-h#imageeffect_datatype). |
| double doubleValue | Double-precision floating-point value, corresponding to [EFFECT_DATA_TYPE_DOUBLE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-effect-filter-h#imageeffect_datatype). |
| char charValue | Byte value, corresponding to [EFFECT_DATA_TYPE_CHAR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-effect-filter-h#imageeffect_datatype). |
| long longValue | Long integer, corresponding to [EFFECT_DATA_TYPE_LONG](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-effect-filter-h#imageeffect_datatype). |
| bool boolValue | Boolean value, corresponding to [EFFECT_DATA_TYPE_BOOL](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-effect-filter-h#imageeffect_datatype). |
| void *ptrValue | Pointer value, corresponding to [EFFECT_DATA_TYPE_PTR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-effect-filter-h#imageeffect_datatype). |

---
title: "OH_Drawing_String"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-string
fileName: capi-drawing-oh-drawing-string
lang: en
section: "Guides and API references > API references > Graphics > ArkGraphics 2D > C APIs > Structs"
updated: "2026-12-02 11:53:47"
---
# OH_Drawing_String

```
typedef struct {...} OH_Drawing_String
```

#### Overview

This struct describes a string of characters encoded in UTF-16.

**Since**: 14

**Related module**: [Drawing](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing)

**Header file**: [drawing_types.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-types-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| uint8_t* strData | Pointer to a byte array that stores characters in the UTF-16 encoding format. |
| uint32_t strLen | Actual length of the string that **strData** points to, in bytes. |

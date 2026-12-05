---
title: "OH_Drawing_FontGenericInfo"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-fontgenericinfo
fileName: capi-drawing-oh-drawing-fontgenericinfo
lang: en
section: "Guides and API references > API references > Graphics > ArkGraphics 2D > C APIs > Structs"
updated: "2026-12-02 11:53:44"
---
# OH_Drawing_FontGenericInfo

```
typedef struct {...} OH_Drawing_FontGenericInfo
```

#### Overview

This struct describes the information about generic fonts supported by the system.

**Since**: 12

**Related module**: [Drawing](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing)

**Header file**: [drawing_text_typography.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-text-typography-h)

#### Total

#### Member Variables

| Name | Description |
| --- | --- |
| char* familyName | Pointer to the name of a font family. |
| size_t aliasInfoSize | Number of font aliases. |
| size_t adjustInfoSize | Number of font weight mappings. |
| [OH_Drawing_FontAliasInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-fontaliasinfo)* aliasInfoSet | Pointer to a set of font aliases. |
| [OH_Drawing_FontAdjustInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-fontadjustinfo)* adjustInfoSet | Pointer to a set of font weight mappings. |

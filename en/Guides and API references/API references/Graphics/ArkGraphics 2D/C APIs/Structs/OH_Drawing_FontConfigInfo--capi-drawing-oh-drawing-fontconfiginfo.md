---
title: "OH_Drawing_FontConfigInfo"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-fontconfiginfo
fileName: capi-drawing-oh-drawing-fontconfiginfo
lang: en
section: "Guides and API references > API references > Graphics > ArkGraphics 2D > C APIs > Structs"
updated: "2026-12-02 11:53:44"
---
# OH_Drawing_FontConfigInfo

```
typedef struct {...} OH_Drawing_FontConfigInfo
```

#### Overview

This struct describes the information about a system font configuration.

**Since**: 12

**Related module**: [Drawing](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing)

**Header file**: [drawing_text_typography.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-text-typography-h)

#### Total

#### Member Variables

| Name | Description |
| --- | --- |
| size_t fontDirSize | Number of system font file paths. |
| size_t fontGenericInfoSize | Number of generic fonts. |
| size_t fallbackGroupSize | Number of font fallbacks. |
| char** fontDirSet | Double pointer to the system font file paths. |
| [OH_Drawing_FontGenericInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-fontgenericinfo)* fontGenericInfoSet | Pointer to a set of generic fonts. |
| [OH_Drawing_FontFallbackGroup](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-fontfallbackgroup)* fallbackGroupSet | Pointer to a set of font fallbacks. |

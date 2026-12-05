---
title: "OH_Drawing_TypefaceFallbackInfo"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-typefacefallbackinfo
fileName: capi-drawing-oh-drawing-typefacefallbackinfo
lang: en
section: "Guides and API references > API references > Graphics > ArkGraphics 2D > C APIs > Structs"
updated: "2026-12-02 11:53:48"
---
# OH_Drawing_TypefaceFallbackInfo

```
typedef struct {...} OH_Drawing_TypefaceFallbackInfo
```

#### Overview

Defines the structure for font fallback information, which contains an array of glyphs that use the same fallback font.

**System capability**: SystemCapability.Graphic.Graphic2D.NativeDrawing

**Since:** 26.0.1

**Related module**: [Drawing](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing)

**Header file**: [drawing_font.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-font-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [OH_Drawing_Typeface](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-typeface) *typeface | Pointer to the matched font object. **Since:** 26.0.1 |
| uint16_t *glyphIds | Pointer to the glyph ID array. **Since:** 26.0.1 |
| uint32_t glyphCount | Size of the glyph ID array glyphIds. **Since:** 26.0.1 |

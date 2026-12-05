---
title: "OH_Drawing_StrutStyle"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-strutstyle
fileName: capi-drawing-oh-drawing-strutstyle
lang: en
section: "Guides and API references > API references > Graphics > ArkGraphics 2D > C APIs > Structs"
updated: "2026-12-02 11:53:47"
---
# OH_Drawing_StrutStyle

```
typedef struct {...} OH_Drawing_StrutStyle
```

#### Overview

This struct describes a strut style. The strut style determines the line spacing, baseline alignment mode, and other properties related to the line height when drawing text.

**Since**: 12

**Related module**: [Drawing](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing)

**Header file**: [drawing_text_typography.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-text-typography-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [OH_Drawing_FontWeight](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-text-typography-h#oh_drawing_fontweight) weight | Font weight used for calculating the strut. |
| [OH_Drawing_FontStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-text-typography-h#oh_drawing_fontstyle) style | Font style used when computing the strut. |
| double size | Size of the ascent plus descent in the logical pixels. |
| double heightScale | Scale factor of the line height. |
| bool heightOverride | Whether to enable height override. **true**: enabled; **false**: disabled. |
| bool halfLeading | Whether to enable half leading. **true**: enabled; **false**: disabled. |
| double leading | Custom leading to be applied to the strut. |
| bool forceStrutHeight | Whether to forcibly use the strut height for all rows. **true** means yes; **false** otherwise. |
| size_t familiesSize | Number of font families. |
| char** families | Double pointer to the font families used for calculating the strut. |

---
title: "OH_Drawing_FontFallbackGroup"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-fontfallbackgroup
fileName: capi-drawing-oh-drawing-fontfallbackgroup
lang: en
section: "Guides and API references > API references > Graphics > ArkGraphics 2D > C APIs > Structs"
updated: "2026-12-02 11:53:44"
---
# OH_Drawing_FontFallbackGroup

```
typedef struct {...} OH_Drawing_FontFallbackGroup
```

#### Overview

This struct describes the information about a font fallback group.

**Since**: 12

**Related module**: [Drawing](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing)

**Header file**: [drawing_text_typography.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-text-typography-h)

#### Total

#### Member Variables

| Name | Description |
| --- | --- |
| char* groupName | Name of the font group corresponding to the fallback font group. If the value is empty, all fonts in the fallback font group list can be used. |
| size_t fallbackInfoSize | Number of font fallbacks. |
| [OH_Drawing_FontFallbackInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-fontfallbackinfo)* fallbackInfoSet | List of fallback font groups. |

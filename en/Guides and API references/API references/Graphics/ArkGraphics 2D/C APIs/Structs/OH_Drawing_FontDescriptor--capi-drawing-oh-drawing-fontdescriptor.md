---
title: "OH_Drawing_FontDescriptor"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-fontdescriptor
fileName: capi-drawing-oh-drawing-fontdescriptor
lang: en
section: "Guides and API references > API references > Graphics > ArkGraphics 2D > C APIs > Structs"
updated: "2026-12-02 11:53:43"
---
# OH_Drawing_FontDescriptor

```
typedef struct {...} OH_Drawing_FontDescriptor
```

#### Overview

This struct describes the detailed information about a system font.

**Since**: 12

**Related module**: [Drawing](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing)

**Header file**: [drawing_text_typography.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-text-typography-h)

#### Total

#### Member Variables

| Name | Description |
| --- | --- |
| char* path | File path of the system font. |
| char* postScriptName | PostScript name that uniquely identifies the system font. |
| char* fullName | Full name of the system font. |
| char* fontFamily | Family of the system font. |
| char* fontSubfamily | Subfamily of the system font. |
| int weight | Weight of the system font. |
| int width | Width of the system font. |
| int italic | Slope of the system font. |
| bool monoSpace | Whether the system font is monospaced. The value true indicates a monospaced font, and false indicates a non-monospaced font. |
| bool symbolic | Whether the system font supports symbols. **true** means yes; **false** otherwise. |

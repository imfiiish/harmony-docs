---
title: "OH_Drawing_LineMetrics"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-linemetrics
fileName: capi-drawing-oh-drawing-linemetrics
lang: en
section: "Guides and API references > API references > Graphics > ArkGraphics 2D > C APIs > Structs"
updated: "2026-12-02 11:53:43"
---
# OH_Drawing_LineMetrics

```
typedef struct OH_Drawing_LineMetrics {...} OH_Drawing_LineMetrics
```

#### Overview

This struct describes the measurement information about a line of text.

**Since**: 12

**Related module**: [Drawing](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing)

**Header file**: [drawing_text_typography.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-text-typography-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| double ascender | Height of a character above the baseline, after taking the absolute value. |
| double descender | Height of a character below the baseline, after taking the absolute value. |
| double capHeight | Height of an uppercase letter above the baseline. |
| double xHeight | Height of a lowercase letter, specifically the lowercase x, not including ascenders and descenders. |
| double width | Horizontal space taken up by a character. |
| double height | Line height. |
| double x | Distance from the left edge of the leftmost character to the left edge of the container. For left alignment, the value is 0. For right alignment, the value is the container width minus the text width. |
| double y | Height from the top edge of the character to the top of the container. The first line is 0, and the second line is the height of the first line. |
| size_t startIndex | Index of the first character in the line. |
| size_t endIndex | Index of the last character in the line. |
| [OH_Drawing_Font_Metrics](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-font-metrics) firstCharMetrics | Measurement information of the first character. |

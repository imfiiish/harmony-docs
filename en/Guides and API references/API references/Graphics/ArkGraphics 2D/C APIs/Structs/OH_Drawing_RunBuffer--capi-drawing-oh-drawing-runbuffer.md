---
title: "OH_Drawing_RunBuffer"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-runbuffer
fileName: capi-drawing-oh-drawing-runbuffer
lang: en
section: "Guides and API references > API references > Graphics > ArkGraphics 2D > C APIs > Structs"
updated: "2026-12-02 11:53:43"
---
# OH_Drawing_RunBuffer

```
typedef struct {...} OH_Drawing_RunBuffer
```

#### Overview

This struct describes a run, which provides storage for glyphs and positions.

**Since**: 11

**Related module**: [Drawing](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing)

**Header file**: [drawing_text_blob.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-text-blob-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| uint16_t* glyphs | Stores glyph indexes. |
| float* pos | Stores the position of the text. The unit is physical pixels (px). |
| char* utf8text | Storage for UTF-8 encoded text units in the run. |
| uint32_t* clusters | Storage for glyph clusters (index of the UTF-8 encoded text unit) in the run. |

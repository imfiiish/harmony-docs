---
title: "OH_Drawing_FontAliasInfo"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-fontaliasinfo
fileName: capi-drawing-oh-drawing-fontaliasinfo
lang: en
section: "Guides and API references > API references > Graphics > ArkGraphics 2D > C APIs > Structs"
updated: "2026-12-02 11:53:44"
---
# OH_Drawing_FontAliasInfo

```
typedef struct {...} OH_Drawing_FontAliasInfo
```

#### Overview

This struct describes the information about a font alias.

**Since**: 12

**Related module**: [Drawing](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing)

**Header file**: [drawing_text_typography.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-text-typography-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| char* familyName | Pointer to the name of a font family. |
| int weight | Font weight value. If the value is greater than 0, the font family contains only the font with the specified weight. If the value is 0, the font family contains all fonts. |

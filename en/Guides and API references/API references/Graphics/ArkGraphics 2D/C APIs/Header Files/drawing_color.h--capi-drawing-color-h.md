---
title: "drawing_color.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-color-h
fileName: capi-drawing-color-h
lang: en
section: "Guides and API references > API references > Graphics > ArkGraphics 2D > C APIs > Header Files"
updated: "2026-12-02 11:53:42"
---
# drawing_color.h

#### Overview

This module defines the functions related to colors.

This module adopts a single-thread model. The caller must manage thread safety and context state switching.

**File to include**: <native_drawing/drawing_color.h>

**Library**: libnative_drawing.so

**System capability**: SystemCapability.Graphic.Graphic2D.NativeDrawing

**Since**: 8

**Related module**: [Drawing](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing)

#### Summary

#### Functions

| Name | Description |
| --- | --- |
| [uint32_t OH_Drawing_ColorSetArgb(uint32_t alpha, uint32_t red, uint32_t green, uint32_t blue)](#oh_drawing_colorsetargb) | Converts four variables (alpha, red, green, and blue) into a 32-bit (ARGB) variable that describes a color. |

#### Function Description

#### OH_Drawing_ColorSetArgb()

```
uint32_t OH_Drawing_ColorSetArgb(uint32_t alpha, uint32_t red, uint32_t green, uint32_t blue)
```

**Description**

Converts four variables (alpha, red, green, and blue) into a 32-bit (ARGB) variable that describes a color.

**System capability**: SystemCapability.Graphic.Graphic2D.NativeDrawing

**Since**: 8

**Parameters**

| Name | Description |
| --- | --- |
| uint32_t alpha | Alpha, which is a variable ranging from 0x00 to 0xFF. |
| uint32_t red | Read, which is a variable ranging from 0x00 to 0xFF. |
| uint32_t green | Green, which is a variable ranging from 0x00 to 0xFF. |
| uint32_t blue | Blue, which is a variable ranging from 0x00 to 0xFF. |

**Return value**

| Type | Description |
| --- | --- |
| uint32_t | Returns a 32-bit (ARGB) variable that describes the color. |

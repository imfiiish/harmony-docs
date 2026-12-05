---
title: "drawing_color_space.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-color-space-h
fileName: capi-drawing-color-space-h
lang: en
section: "Guides and API references > API references > Graphics > ArkGraphics 2D > C APIs > Header Files"
updated: "2026-12-02 11:53:43"
---
# drawing_color_space.h

#### Overview

This module defines the functions related to color space.

This module adopts a single-thread model. The caller must manage thread safety and context state switching.

**File to include:** <native_drawing/drawing_color_space.h>

**Library**: libnative_drawing.so

**System capability**: SystemCapability.Graphic.Graphic2D.NativeDrawing

**Since**: 12

**Related module**: [Drawing](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing)

#### Summary

#### Functions

| Name | Description |
| --- | --- |
| [OH_Drawing_ColorSpace* OH_Drawing_ColorSpaceCreateSrgb(void)](#oh_drawing_colorspacecreatesrgb) | Creates an sRGB color space. |
| [OH_Drawing_ColorSpace* OH_Drawing_ColorSpaceCreateSrgbLinear(void)](#oh_drawing_colorspacecreatesrgblinear) | Creates an sRGB linear (Gamma 1.0) color space. |
| [void OH_Drawing_ColorSpaceDestroy(OH_Drawing_ColorSpace* colorSpace)](#oh_drawing_colorspacedestroy) | Destroys an **OH_Drawing_ColorSpace** object and reclaims the memory occupied by the object. |

#### Function Description

#### OH_Drawing_ColorSpaceCreateSrgb()

```
OH_Drawing_ColorSpace* OH_Drawing_ColorSpaceCreateSrgb(void)
```

**Description**

Creates an sRGB color space.

**System capability**: SystemCapability.Graphic.Graphic2D.NativeDrawing

**Since**: 12

**Returns**

| Type | Description |
| --- | --- |
| [OH_Drawing_ColorSpace](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-colorspace)* | Returns a pointer to the [OH_Drawing_ColorSpace](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-colorspace) object created. |

#### OH_Drawing_ColorSpaceCreateSrgbLinear()

```
OH_Drawing_ColorSpace* OH_Drawing_ColorSpaceCreateSrgbLinear(void)
```

**Description**

Creates an sRGB linear (Gamma 1.0) color space.

**System capability**: SystemCapability.Graphic.Graphic2D.NativeDrawing

**Since**: 12

**Returns**

| Type | Description |
| --- | --- |
| [OH_Drawing_ColorSpace](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-colorspace)* | Returns a pointer to the [OH_Drawing_ColorSpace](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-colorspace) object created. |

#### OH_Drawing_ColorSpaceDestroy()

```
void OH_Drawing_ColorSpaceDestroy(OH_Drawing_ColorSpace* colorSpace)
```

**Description**

Destroys an **OH_Drawing_ColorSpace** object and reclaims the memory occupied by the object.

**System capability**: SystemCapability.Graphic.Graphic2D.NativeDrawing

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OH_Drawing_ColorSpace](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-colorspace)* colorSpace | Pointer to an [OH_Drawing_ColorSpace](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-colorspace) object. |

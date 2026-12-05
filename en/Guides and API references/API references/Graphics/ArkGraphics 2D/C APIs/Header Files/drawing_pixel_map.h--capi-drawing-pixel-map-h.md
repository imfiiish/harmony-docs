---
title: "drawing_pixel_map.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-pixel-map-h
fileName: capi-drawing-pixel-map-h
lang: en
section: "Guides and API references > API references > Graphics > ArkGraphics 2D > C APIs > Header Files"
updated: "2026-12-02 11:53:47"
---
# drawing_pixel_map.h

#### Overview

This file declares the functions related to the pixel map in the drawing module.

**File to include**: <native_drawing/drawing_pixel_map.h>

**Library**: libnative_drawing.so

**System capability**: SystemCapability.Graphic.Graphic2D.NativeDrawing

**Since**: 12

**Related module**: [Drawing](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing)

#### Summary

#### Structs

| Name | typedef Keyword | Description |
| --- | --- | --- |
| [NativePixelMap_](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-nativepixelmap-) | NativePixelMap_ | Defines a pixel map defined by the image framework. |
| [OH_PixelmapNative](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-pixelmapnative) | OH_PixelmapNative | Defines a pixel map defined by the image framework. |

#### Functions

| Name | Description |
| --- | --- |
| [OH_Drawing_PixelMap* OH_Drawing_PixelMapGetFromNativePixelMap(NativePixelMap_* nativePixelMap)](#oh_drawing_pixelmapgetfromnativepixelmap) | Obtains the pixel map defined by this module from a pixel map defined by the image framework. |
| [OH_Drawing_PixelMap* OH_Drawing_PixelMapGetFromOhPixelMapNative(OH_PixelmapNative* pixelmapNative)](#oh_drawing_pixelmapgetfromohpixelmapnative) | Obtains the pixel map defined by this module from a pixel map defined by the image framework. |
| [void OH_Drawing_PixelMapDissolve(OH_Drawing_PixelMap* pixelMap)](#oh_drawing_pixelmapdissolve) | Removes the relationship between a pixel map defined by this module and a pixel map defined by the image framework. The relationship is established by calling [OH_Drawing_PixelMapGetFromNativePixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-pixel-map-h#oh_drawing_pixelmapgetfromnativepixelmap) or [OH_Drawing_PixelMapGetFromOhPixelMapNative](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-pixel-map-h#oh_drawing_pixelmapgetfromohpixelmapnative). |

#### Function Description

#### OH_Drawing_PixelMapGetFromNativePixelMap()

```
OH_Drawing_PixelMap* OH_Drawing_PixelMapGetFromNativePixelMap(NativePixelMap_* nativePixelMap)
```

**Description**

Obtains the pixel map defined by this module from a pixel map defined by the image framework.

**System capability**: SystemCapability.Graphic.Graphic2D.NativeDrawing

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [NativePixelMap_](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-nativepixelmap-)* nativePixelMap | Pointer to a [NativePixelMap_](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-nativepixelmap-) object, which is the pixel map defined by the image framework. |

**Returns**

| Type | Description |
| --- | --- |
| [OH_Drawing_PixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-pixelmap)* | Returns the pointer to an [OH_Drawing_PixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-pixelmap) object, which is the pixel map defined by this module. If NULL is returned, the creation fails. The possible failure cause is that **NativePixelMap_** is NULL. |

#### OH_Drawing_PixelMapGetFromOhPixelMapNative()

```
OH_Drawing_PixelMap* OH_Drawing_PixelMapGetFromOhPixelMapNative(OH_PixelmapNative* pixelmapNative)
```

**Description**

Obtains the pixel map defined by this module from a pixel map defined by the image framework.

**System capability**: SystemCapability.Graphic.Graphic2D.NativeDrawing

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OH_PixelmapNative](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-pixelmapnative)* pixelmapNative | Pointer to a [OH_PixelmapNative](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-pixelmapnative) object, which is the pixel map defined by the image framework. |

**Returns**

| Type | Description |
| --- | --- |
| [OH_Drawing_PixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-pixelmap)* | Returns the pointer to an [OH_Drawing_PixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-pixelmap) object, which is the pixel map defined by this module. If NULL is returned, the creation fails. The possible failure cause is that **OH_PixelmapNative** is NULL. |

#### OH_Drawing_PixelMapDissolve()

```
void OH_Drawing_PixelMapDissolve(OH_Drawing_PixelMap* pixelMap)
```

**Description**

Removes the relationship between a pixel map defined by this module and a pixel map defined by the image framework. The relationship is established by calling [OH_Drawing_PixelMapGetFromNativePixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-pixel-map-h#oh_drawing_pixelmapgetfromnativepixelmap) or [OH_Drawing_PixelMapGetFromOhPixelMapNative](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-pixel-map-h#oh_drawing_pixelmapgetfromohpixelmapnative).

**System capability**: SystemCapability.Graphic.Graphic2D.NativeDrawing

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OH_Drawing_PixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-pixelmap)* pixelMap | Pointer to an [OH_Drawing_PixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-pixelmap) object. |

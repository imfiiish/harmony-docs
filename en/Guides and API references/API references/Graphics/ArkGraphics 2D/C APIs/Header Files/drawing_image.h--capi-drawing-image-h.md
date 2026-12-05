---
title: "drawing_image.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-image-h
fileName: capi-drawing-image-h
lang: en
section: "Guides and API references > API references > Graphics > ArkGraphics 2D > C APIs > Header Files"
updated: "2026-12-02 11:53:43"
---
# drawing_image.h

#### Overview

This file declares the functions related to images.

This module uses a single-thread model, and the caller must manage thread safety and context state switching.

**File to include:** <native_drawing/drawing_image.h>

**Library**: libnative_drawing.so

**System capability**: SystemCapability.Graphic.Graphic2D.NativeDrawing

**Since**: 12

**Related module**: [Drawing](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing)

#### Summary

#### Functions

| Name | Description |
| --- | --- |
| [OH_Drawing_Image* OH_Drawing_ImageCreate(void)](#oh_drawing_imagecreate) | Creates an image object that describes a two-dimensional pixel array to be drawn. After use, you must call [OH_Drawing_ImageDestroy()](#oh_drawing_imagedestroy) to destroy the image object and reclaim the memory. Otherwise, a memory leak occurs. |
| [void OH_Drawing_ImageDestroy(OH_Drawing_Image* image)](#oh_drawing_imagedestroy) | Destroys an image object and reclaims the memory occupied by the object. It is used together with [OH_Drawing_ImageCreate()](#oh_drawing_imagecreate) to destroy the image object created by the latter. After destruction, the image object pointer should not be used again. Otherwise, undefined behavior may occur. |
| [bool OH_Drawing_ImageBuildFromBitmap(OH_Drawing_Image* image, OH_Drawing_Bitmap* bitmap)](#oh_drawing_imagebuildfrombitmap) | Constructs the content of an image object from a bitmap, sharing or copying the bitmap pixels. In scenarios where existing bitmap data needs to be drawn as an image on a canvas, you can use this interface to construct the bitmap data into an image object. If the bitmap is marked as immutable, the pixel memory is shared. If the bitmap is not marked as immutable (that is, the bitmap is mutable), the pixel memory is copied. This interface generates an error code, which can be viewed through [OH_Drawing_ErrorCodeGet](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-error-code-h#oh_drawing_errorcodeget). If either image or bitmap is NULL, the error code OH_DRAWING_ERROR_INVALID_PARAMETER is returned. |
| [int32_t OH_Drawing_ImageGetWidth(OH_Drawing_Image* image)](#oh_drawing_imagegetwidth) | Obtains the width of an image, in physical pixels (px), that is, the number of pixels per row. This interface generates an error code, which can be viewed through [OH_Drawing_ErrorCodeGet](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-error-code-h#oh_drawing_errorcodeget). If image is NULL, the error code OH_DRAWING_ERROR_INVALID_PARAMETER is returned. |
| [int32_t OH_Drawing_ImageGetHeight(OH_Drawing_Image* image)](#oh_drawing_imagegetheight) | Obtains the height of an image, in physical pixels (px), that is, the number of pixel rows. This interface generates an error code, which can be viewed through [OH_Drawing_ErrorCodeGet](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-error-code-h#oh_drawing_errorcodeget). If image is NULL, the error code OH_DRAWING_ERROR_INVALID_PARAMETER is returned. |
| [void OH_Drawing_ImageGetImageInfo(OH_Drawing_Image* image, OH_Drawing_Image_Info* imageInfo)](#oh_drawing_imagegetimageinfo) | Obtains image information. After this interface is called, the passed image information object is filled. This interface generates an error code, which can be viewed through [OH_Drawing_ErrorCodeGet](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-error-code-h#oh_drawing_errorcodeget). If either image or imageInfo is NULL, the error code OH_DRAWING_ERROR_INVALID_PARAMETER is returned. |

#### Function Description

#### OH_Drawing_ImageCreate()

```
OH_Drawing_Image* OH_Drawing_ImageCreate(void)
```

**Description**

Creates an image object that describes a two-dimensional pixel array to be drawn. After use, you must call [OH_Drawing_ImageDestroy](#oh_drawing_imagedestroy) to destroy the image object and reclaim the memory. Otherwise, a memory leak occurs.

**System capability**: SystemCapability.Graphic.Graphic2D.NativeDrawing

**Since**: 12

**Returns**

| Type | Description |
| --- | --- |
| [OH_Drawing_Image](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-image)* | Returns a pointer to the created [OH_Drawing_Image](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-image) object. |

#### OH_Drawing_ImageDestroy()

```
void OH_Drawing_ImageDestroy(OH_Drawing_Image* image)
```

**Description**

Destroys an image object and reclaims the memory occupied by the object. It is used together with [OH_Drawing_ImageCreate()](#oh_drawing_imagecreate) to destroy the image object created by the latter. After destruction, the image object pointer should not be used again. Otherwise, undefined behavior may occur.

**System capability**: SystemCapability.Graphic.Graphic2D.NativeDrawing

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OH_Drawing_Image](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-image)* image | Pointer to the image object [OH_Drawing_Image](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-image) created by [OH_Drawing_ImageCreate()](#oh_drawing_imagecreate), used to destroy the image object and reclaim memory. The pointer should not be used after destruction; otherwise, undefined behavior may occur. |

#### OH_Drawing_ImageBuildFromBitmap()

```
bool OH_Drawing_ImageBuildFromBitmap(OH_Drawing_Image* image, OH_Drawing_Bitmap* bitmap)
```

**Description**

Constructs the content of an image object from a bitmap, sharing or copying the bitmap pixels. In scenarios where existing bitmap data needs to be drawn as an image on a canvas, you can use this interface to construct the bitmap data into an image object. If the bitmap is marked as immutable, the pixel memory is shared. If the bitmap is not marked as immutable (that is, the bitmap is mutable), the pixel memory is copied.

This interface generates an error code, which can be viewed through [OH_Drawing_ErrorCodeGet](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-error-code-h#oh_drawing_errorcodeget).

If either image or bitmap is NULL, the error code OH_DRAWING_ERROR_INVALID_PARAMETER is returned.

**System capability**: SystemCapability.Graphic.Graphic2D.NativeDrawing

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OH_Drawing_Image](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-image)* image | Pointer to the image object [OH_Drawing_Image](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-image), used as the target object to receive the content of the image object constructed from the bitmap. When the bitmap is marked as immutable, the pixel memory of the image object is shared with the bitmap instead of being copied independently. |
| [OH_Drawing_Bitmap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-bitmap)* bitmap | Pointer to the bitmap object [OH_Drawing_Bitmap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-bitmap), used as the source data to construct the content of the image object. If the bitmap is marked as immutable, the pixel memory is shared; if the bitmap is not marked as immutable (that is, the bitmap is in a mutable state), the pixel memory will be copied. |

**Returns**

| Type | Description |
| --- | --- |
| bool | The function returns true if the image content is constructed successfully, and false if the image content fails to be constructed. |

#### OH_Drawing_ImageGetWidth()

```
int32_t OH_Drawing_ImageGetWidth(OH_Drawing_Image* image)
```

**Description**

Obtains the width of an image, in physical pixels (px), that is, the number of pixels per row.

This interface generates an error code, which can be viewed through [OH_Drawing_ErrorCodeGet](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-error-code-h#oh_drawing_errorcodeget).

If image is NULL, the error code OH_DRAWING_ERROR_INVALID_PARAMETER is returned.

**System capability**: SystemCapability.Graphic.Graphic2D.NativeDrawing

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OH_Drawing_Image](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-image)* image | Pointer to the [OH_Drawing_Image](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-image) object whose width is to be obtained. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | The function returns the image width, in physical pixels (px), that is, the number of pixels per row. |

#### OH_Drawing_ImageGetHeight()

```
int32_t OH_Drawing_ImageGetHeight(OH_Drawing_Image* image)
```

**Description**

Obtains the height of an image, in physical pixels (px), that is, the number of pixel rows.

This interface generates an error code, which can be viewed through [OH_Drawing_ErrorCodeGet](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-error-code-h#oh_drawing_errorcodeget).

If image is NULL, the error code OH_DRAWING_ERROR_INVALID_PARAMETER is returned.

**System capability**: SystemCapability.Graphic.Graphic2D.NativeDrawing

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OH_Drawing_Image](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-image)* image | Pointer to the [OH_Drawing_Image](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-image) object whose height is to be obtained. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | Image height, in physical pixels, that is, the number of pixel rows. |

#### OH_Drawing_ImageGetImageInfo()

```
void OH_Drawing_ImageGetImageInfo(OH_Drawing_Image* image, OH_Drawing_Image_Info* imageInfo)
```

**Description**

Obtains image information. After this interface is called, the passed image information object is filled.

This interface generates an error code, which can be viewed through [OH_Drawing_ErrorCodeGet](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-error-code-h#oh_drawing_errorcodeget).

If either image or imageInfo is NULL, the error code OH_DRAWING_ERROR_INVALID_PARAMETER is returned.

**System capability**: SystemCapability.Graphic.Graphic2D.NativeDrawing

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OH_Drawing_Image](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-image)* image | Pointer to the image object [OH_Drawing_Image](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-image), which serves as the data source of the image information. |
| [OH_Drawing_Image_Info](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-image-info)* imageInfo | Pointer to the image information object [OH_Drawing_Image_Info](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-image-info), which serves as an output parameter for receiving the obtained image information. After this API is called, the object is filled. Developers can create it by declaring the [OH_Drawing_Image_Info](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-image-info) struct. |

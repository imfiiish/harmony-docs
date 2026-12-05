---
title: "drawing_bitmap.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-bitmap-h
fileName: capi-drawing-bitmap-h
lang: en
section: "Guides and API references > API references > Graphics > ArkGraphics 2D > C APIs > Header Files"
updated: "2026-12-02 11:53:42"
---
# drawing_bitmap.h

#### Overview

The file defines bitmap-related functions, supporting operations such as creating and destroying bitmaps, initializing the width, height, and pixel format, obtaining the bitmap width, height, row bytes, pixel storage format, alpha format, pixel address, and bitmap information, and reading bitmap pixel data into a specified memory buffer.

This module uses a single-thread model policy, and the caller is required to manage thread safety and context state switching.

**File to include**: <native_drawing/drawing_bitmap.h>

**Library**: libnative_drawing.so

**System capability**: SystemCapability.Graphic.Graphic2D.NativeDrawing

**Since**: 8

**Related module**: [Drawing](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing)

#### Summary

#### Structs

| Name | typedef Keyword | Description |
| --- | --- | --- |
| [OH_Drawing_BitmapFormat](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-bitmapformat) | OH_Drawing_BitmapFormat | Defines the pixel format of a bitmap, including the color type and alpha type. |

#### Functions

| Name | Description |
| --- | --- |
| [OH_Drawing_Bitmap* OH_Drawing_BitmapCreate(void)](#oh_drawing_bitmapcreate) | Used to create a bitmap object. After the bitmap object created by this method is no longer needed, [OH_Drawing_BitmapDestroy](#oh_drawing_bitmapdestroy) must be called to destroy it and release the memory. Otherwise, a memory leak occurs. |
| [void OH_Drawing_BitmapDestroy(OH_Drawing_Bitmap* bitmap)](#oh_drawing_bitmapdestroy) | Used to destroy a bitmap object and reclaim the memory occupied by the object. It should be used together with [OH_Drawing_BitmapCreate](#oh_drawing_bitmapcreate) or [OH_Drawing_BitmapCreateFromPixels](#oh_drawing_bitmapcreatefrompixels) to release the created bitmap object and avoid memory leaks. |
| [OH_Drawing_Bitmap* OH_Drawing_BitmapCreateFromPixels(OH_Drawing_Image_Info* imageInfo, void* pixels, uint32_t rowBytes)](#oh_drawing_bitmapcreatefrompixels) | Used to create a bitmap object and set the memory address for storing bitmap pixels to the memory address requested by the developer. After the bitmap object created by this method is no longer needed, [OH_Drawing_BitmapDestroy](#oh_drawing_bitmapdestroy) must be called to destroy it and release the memory. Otherwise, a memory leak occurs. This API may generate an error code, which can be viewed through [OH_Drawing_ErrorCodeGet](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-error-code-h#oh_drawing_errorcodeget). If either imageInfo or pixels is NULL, or rowBytes is 0, OH_DRAWING_ERROR_INVALID_PARAMETER is returned. |
| [void OH_Drawing_BitmapBuild(OH_Drawing_Bitmap* bitmap, const uint32_t width, const uint32_t height, const OH_Drawing_BitmapFormat* bitmapFormat)](#oh_drawing_bitmapbuild) | Initializes the width and height of a bitmap and sets the pixel format for the bitmap. This API may return an error code. For details, call [OH_Drawing_ErrorCodeGet](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-error-code-h#oh_drawing_errorcodeget). If either **bitmap** or **bitmapFormat** is NULL, **OH_DRAWING_ERROR_INVALID_PARAMETER** is returned. |
| [uint32_t OH_Drawing_BitmapGetWidth(OH_Drawing_Bitmap* bitmap)](#oh_drawing_bitmapgetwidth) | Obtains the width of a bitmap. This API may return an error code. For details, call [OH_Drawing_ErrorCodeGet](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-error-code-h#oh_drawing_errorcodeget). If **bitmap** is NULL, **OH_DRAWING_ERROR_INVALID_PARAMETER** is returned. |
| [uint32_t OH_Drawing_BitmapGetHeight(OH_Drawing_Bitmap* bitmap)](#oh_drawing_bitmapgetheight) | Obtains the height of a bitmap. This API may return an error code. For details, call [OH_Drawing_ErrorCodeGet](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-error-code-h#oh_drawing_errorcodeget). If **bitmap** is NULL, **OH_DRAWING_ERROR_INVALID_PARAMETER** is returned. |
| [OH_Drawing_ErrorCode OH_Drawing_BitmapGetRowBytes(OH_Drawing_Bitmap* bitmap, uint32_t* bytes)](#oh_drawing_bitmapgetrowbytes) | Obtains the number of bytes per row of the specified bitmap. |
| [OH_Drawing_ColorFormat OH_Drawing_BitmapGetColorFormat(OH_Drawing_Bitmap* bitmap)](#oh_drawing_bitmapgetcolorformat) | Obtains the pixel format of a bitmap. This API may return an error code. For details, call [OH_Drawing_ErrorCodeGet](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-error-code-h#oh_drawing_errorcodeget). If **bitmap** is NULL, **OH_DRAWING_ERROR_INVALID_PARAMETER** is returned. |
| [OH_Drawing_AlphaFormat OH_Drawing_BitmapGetAlphaFormat(OH_Drawing_Bitmap* bitmap)](#oh_drawing_bitmapgetalphaformat) | Obtains the alpha component of a bitmap. This API may return an error code. For details, call [OH_Drawing_ErrorCodeGet](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-error-code-h#oh_drawing_errorcodeget). If **bitmap** is NULL, **OH_DRAWING_ERROR_INVALID_PARAMETER** is returned. |
| [void* OH_Drawing_BitmapGetPixels(OH_Drawing_Bitmap* bitmap)](#oh_drawing_bitmapgetpixels) | Obtains the pixel address of a bitmap. You can use this address to obtain the pixel data of the bitmap. This API may return an error code. For details, call [OH_Drawing_ErrorCodeGet](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-error-code-h#oh_drawing_errorcodeget). If **bitmap** is NULL, **OH_DRAWING_ERROR_INVALID_PARAMETER** is returned. |
| [void OH_Drawing_BitmapGetImageInfo(OH_Drawing_Bitmap* bitmap, OH_Drawing_Image_Info* imageInfo)](#oh_drawing_bitmapgetimageinfo) | Obtains the image information of the specified bitmap, including the width, height, color type, and alpha type. This API may return an error code. For details, call [OH_Drawing_ErrorCodeGet](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-error-code-h#oh_drawing_errorcodeget). OH_DRAWING_ERROR_INVALID_PARAMETER is returned if either bitmap or imageInfo is NULL. |
| [bool OH_Drawing_BitmapReadPixels(OH_Drawing_Bitmap* bitmap, const OH_Drawing_Image_Info* dstInfo, void* dstPixels, size_t dstRowBytes, int32_t srcX, int32_t srcY)](#oh_drawing_bitmapreadpixels) | Reads pixels of a rectangle in a bitmap to the specified buffer. This API may return an error code. For details, call [OH_Drawing_ErrorCodeGet](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-error-code-h#oh_drawing_errorcodeget). If any of **bitmap**, **dstInfo**, and **dstPixels** is NULL, **OH_DRAWING_ERROR_INVALID_PARAMETER** is returned. |

#### Function Description

#### OH_Drawing_BitmapCreate()

```
OH_Drawing_Bitmap* OH_Drawing_BitmapCreate(void)
```

**Description**

Used to create a bitmap object. After the bitmap object created by this method is no longer needed, [OH_Drawing_BitmapDestroy](#oh_drawing_bitmapdestroy) must be called to destroy it and release the memory. Otherwise, a memory leak occurs.

**System capability**: SystemCapability.Graphic.Graphic2D.NativeDrawing

**Since**: 8

**Returns**

| Type | Description |
| --- | --- |
| [OH_Drawing_Bitmap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-bitmap)* | The function returns a pointer to the created bitmap object. |

#### OH_Drawing_BitmapDestroy()

```
void OH_Drawing_BitmapDestroy(OH_Drawing_Bitmap* bitmap)
```

**Description**

Used to destroy a bitmap object and reclaim the memory occupied by the object. It should be used together with [OH_Drawing_BitmapCreate()](#oh_drawing_bitmapcreate) or [OH_Drawing_BitmapCreateFromPixels()](#oh_drawing_bitmapcreatefrompixels) to release the created bitmap object and avoid memory leaks.

**System capability**: SystemCapability.Graphic.Graphic2D.NativeDrawing

**Since**: 8

**Parameters**

| Name | Description |
| --- | --- |
| [OH_Drawing_Bitmap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-bitmap)* bitmap | Pointer to an **OH_Drawing_Bitmap** object. |

#### OH_Drawing_BitmapCreateFromPixels()

```
OH_Drawing_Bitmap* OH_Drawing_BitmapCreateFromPixels(OH_Drawing_Image_Info* imageInfo, void* pixels, uint32_t rowBytes)
```

**Description**

Used to create a bitmap object and set the memory address for storing bitmap pixels to the memory address requested by the developer. After the bitmap object created by this method is no longer needed, [OH_Drawing_BitmapDestroy](#oh_drawing_bitmapdestroy) must be called to destroy it and release the memory. Otherwise, a memory leak occurs.

This API may generate an error code, which can be viewed through [OH_Drawing_ErrorCodeGet](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-error-code-h#oh_drawing_errorcodeget).

If either imageInfo or pixels is NULL, or rowBytes is 0, OH_DRAWING_ERROR_INVALID_PARAMETER is returned.

**System capability**: SystemCapability.Graphic.Graphic2D.NativeDrawing

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OH_Drawing_Image_Info](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-image-info)* imageInfo | Pointer to the image info object [OH_Drawing_Image_Info](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-image-info), used to specify the size and pixel format info of the bitmap to be created. |
| void* pixels | Pointer to the start address of the pixel storage memory. The memory is allocated by the developer and must remain valid and sufficiently large while the bitmap is in use. The minimum required memory size is rowBytes × the height value in imageInfo. |
| uint32_t rowBytes | Number of bytes of pixel data in each row. The value 0 is invalid. |

**Returns**

| Type | Description |
| --- | --- |
| [OH_Drawing_Bitmap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-bitmap)* | Returns a pointer to the [OH_Drawing_Bitmap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-bitmap) object created. |

#### OH_Drawing_BitmapBuild()

```
void OH_Drawing_BitmapBuild(OH_Drawing_Bitmap* bitmap, const uint32_t width, const uint32_t height, const OH_Drawing_BitmapFormat* bitmapFormat)
```

**Description**

Initializes the width and height of a bitmap and sets the pixel format for the bitmap.

This API may return an error code. For details, call [OH_Drawing_ErrorCodeGet](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-error-code-h#oh_drawing_errorcodeget).

If either **bitmap** or **bitmapFormat** is NULL, **OH_DRAWING_ERROR_INVALID_PARAMETER** is returned.

**System capability**: SystemCapability.Graphic.Graphic2D.NativeDrawing

**Since**: 8

**Parameters**

| Name | Description |
| --- | --- |
| [OH_Drawing_Bitmap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-bitmap)* bitmap | Pointer to an **OH_Drawing_Bitmap** object. |
| const uint32_t width | Width of the bitmap to initialize, in physical pixels. The value must be greater than 0. |
| const uint32_t height | Height of the bitmap to initialize, in physical pixels. The value must be greater than 0. |
| const [OH_Drawing_BitmapFormat](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-bitmapformat)* bitmapFormat | Pointer to the pixel format of the bitmap to be initialized, including the pixel color type and alpha type. |

#### OH_Drawing_BitmapGetWidth()

```
uint32_t OH_Drawing_BitmapGetWidth(OH_Drawing_Bitmap* bitmap)
```

**Description**

Obtains the width of a bitmap.

This API may return an error code. For details, call [OH_Drawing_ErrorCodeGet](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-error-code-h#oh_drawing_errorcodeget).

If **bitmap** is NULL, **OH_DRAWING_ERROR_INVALID_PARAMETER** is returned.

**System capability**: SystemCapability.Graphic.Graphic2D.NativeDrawing

**Since**: 8

**Parameters**

| Name | Description |
| --- | --- |
| [OH_Drawing_Bitmap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-bitmap)* bitmap | Pointer to an **OH_Drawing_Bitmap** object. |

**Returns**

| Type | Description |
| --- | --- |
| uint32_t | The function returns the bitmap's width. The unit is physical pixel px. |

#### OH_Drawing_BitmapGetHeight()

```
uint32_t OH_Drawing_BitmapGetHeight(OH_Drawing_Bitmap* bitmap)
```

**Description**

Obtains the height of a bitmap.

This API may return an error code. For details, call [OH_Drawing_ErrorCodeGet](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-error-code-h#oh_drawing_errorcodeget).

If **bitmap** is NULL, **OH_DRAWING_ERROR_INVALID_PARAMETER** is returned.

**System capability**: SystemCapability.Graphic.Graphic2D.NativeDrawing

**Since**: 8

**Parameters**

| Name | Description |
| --- | --- |
| [OH_Drawing_Bitmap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-bitmap)* bitmap | Pointer to an **OH_Drawing_Bitmap** object. |

**Returns**

| Type | Description |
| --- | --- |
| uint32_t | The function returns the height of the bitmap. The unit is physical pixel px. |

#### OH_Drawing_BitmapGetRowBytes()

```
OH_Drawing_ErrorCode OH_Drawing_BitmapGetRowBytes(OH_Drawing_Bitmap* bitmap, uint32_t* bytes)
```

**Description**

Obtains the number of bytes per row of the specified bitmap.

**Since**: 26.0.0

**Parameters**

| Name | Description |
| --- | --- |
| [OH_Drawing_Bitmap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-bitmap)* bitmap | Pointer to an **OH_Drawing_Bitmap** object. |
| uint32_t* bytes | Pointer to a uint32_t variable, used as an output parameter to receive the row bytes of the bitmap. |

**Returns:**

| Type | Description |
| --- | --- |
| [OH_Drawing_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-error-code-h#oh_drawing_errorcode) | Result code. Returns OH_DRAWING_SUCCESS if the operation is successful. Returns OH_DRAWING_ERROR_INCORRECT_PARAMETER if bitmap or bytes is a null pointer. |

#### OH_Drawing_BitmapGetColorFormat()

```
OH_Drawing_ColorFormat OH_Drawing_BitmapGetColorFormat(OH_Drawing_Bitmap* bitmap)
```

**Description**

Obtains the pixel format of a bitmap.

This API may return an error code. For details, call [OH_Drawing_ErrorCodeGet](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-error-code-h#oh_drawing_errorcodeget).

If **bitmap** is NULL, **OH_DRAWING_ERROR_INVALID_PARAMETER** is returned.

**System capability**: SystemCapability.Graphic.Graphic2D.NativeDrawing

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OH_Drawing_Bitmap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-bitmap)* bitmap | Pointer to an **OH_Drawing_Bitmap** object. |

**Returns**

| Type | Description |
| --- | --- |
| [OH_Drawing_ColorFormat](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-types-h#oh_drawing_colorformat) | Returns the pixel format. For details about the supported formats, see [OH_Drawing_ColorFormat](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-types-h#oh_drawing_colorformat). |

#### OH_Drawing_BitmapGetAlphaFormat()

```
OH_Drawing_AlphaFormat OH_Drawing_BitmapGetAlphaFormat(OH_Drawing_Bitmap* bitmap)
```

**Description**

Obtains the alpha component of a bitmap.

This API may return an error code. For details, call [OH_Drawing_ErrorCodeGet](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-error-code-h#oh_drawing_errorcodeget).

If **bitmap** is NULL, **OH_DRAWING_ERROR_INVALID_PARAMETER** is returned.

**System capability**: SystemCapability.Graphic.Graphic2D.NativeDrawing

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OH_Drawing_Bitmap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-bitmap)* bitmap | Pointer to an **OH_Drawing_Bitmap** object. |

**Returns**

| Type | Description |
| --- | --- |
| [OH_Drawing_AlphaFormat](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-types-h#oh_drawing_alphaformat) | Returns the alpha component. For details about the supported formats, see [OH_Drawing_AlphaFormat](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-types-h#oh_drawing_alphaformat). |

#### OH_Drawing_BitmapGetPixels()

```
void* OH_Drawing_BitmapGetPixels(OH_Drawing_Bitmap* bitmap)
```

**Description**

Obtains the pixel address of a bitmap. You can use this address to obtain the pixel data of the bitmap.

This API may return an error code. For details, call [OH_Drawing_ErrorCodeGet](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-error-code-h#oh_drawing_errorcodeget).

If **bitmap** is NULL, **OH_DRAWING_ERROR_INVALID_PARAMETER** is returned.

**System capability**: SystemCapability.Graphic.Graphic2D.NativeDrawing

**Since**: 8

**Parameters**

| Name | Description |
| --- | --- |
| [OH_Drawing_Bitmap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-bitmap)* bitmap | Pointer to an **OH_Drawing_Bitmap** object. |

**Returns**

| Type | Description |
| --- | --- |
| void* | Returns the pixel address. |

#### OH_Drawing_BitmapGetImageInfo()

```
void OH_Drawing_BitmapGetImageInfo(OH_Drawing_Bitmap* bitmap, OH_Drawing_Image_Info* imageInfo)
```

**Description**

Obtains the image information of the specified bitmap, including the width, height, color type, and alpha type.

This API may return an error code. For details, call [OH_Drawing_ErrorCodeGet](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-error-code-h#oh_drawing_errorcodeget).

OH_DRAWING_ERROR_INVALID_PARAMETER is returned if either bitmap or imageInfo is NULL.

**System capability**: SystemCapability.Graphic.Graphic2D.NativeDrawing

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OH_Drawing_Bitmap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-bitmap)* bitmap | Pointer to the [OH_Drawing_Bitmap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-bitmap) object. |
| [OH_Drawing_Image_Info](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-image-info)* imageInfo | Pointer to the image info object [OH_Drawing_Image_Info](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-image-info). Used as an output parameter to receive the obtained image info. |

#### OH_Drawing_BitmapReadPixels()

```
bool OH_Drawing_BitmapReadPixels(OH_Drawing_Bitmap* bitmap, const OH_Drawing_Image_Info* dstInfo, void* dstPixels, size_t dstRowBytes, int32_t srcX, int32_t srcY)
```

**Description**

Reads pixels of a rectangle in a bitmap to the specified buffer.

This API may return an error code. For details, call [OH_Drawing_ErrorCodeGet](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-error-code-h#oh_drawing_errorcodeget).

If any of **bitmap**, **dstInfo**, and **dstPixels** is NULL, **OH_DRAWING_ERROR_INVALID_PARAMETER** is returned.

**System capability**: SystemCapability.Graphic.Graphic2D.NativeDrawing

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OH_Drawing_Bitmap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-bitmap)* bitmap | Pointer to an **OH_Drawing_Bitmap** object. |
| const [OH_Drawing_Image_Info](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-image-info)* dstInfo | Pointer to the target image info object [OH_Drawing_Image_Info](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-image-info), used to specify the format info of the target pixels and the width and height of the area to read. |
| void* dstPixels | Pointer to the start address of the memory area for storing the target pixels. The memory is allocated by the developer and must be large enough and valid. The minimum required buffer size is dstRowBytes multiplied by the height value in dstInfo. |
| size_t dstRowBytes | Number of bytes in each row of the target pixel data. The value must be greater than or equal to the minimum number of bytes in each row in the image info object, which is determined by the width and color type of the target area. |
| int32_t srcX | Start x-coordinate for reading pixel data in the source bitmap, in physical pixels. The value must be less than the source bitmap width. |
| int32_t srcY | Start y-coordinate for reading pixel data in the source bitmap, in physical pixels. The value must be less than the source bitmap height. |

**Returns**

| Type | Description |
| --- | --- |
| bool | Result indicating whether the API call succeeds. true indicates that the read succeeds, and false indicates that the read fails. |

---
title: "drawing_filter.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-filter-h
fileName: capi-drawing-filter-h
lang: en
section: "Guides and API references > API references > Graphics > ArkGraphics 2D > C APIs > Header Files"
updated: "2026-12-02 11:53:43"
---
# drawing_filter.h

#### Overview

Declares functions related to the filter object in the drawing module.

This module adopts a single-thread model policy, and the caller must manage thread safety and context state switching.

**File to include**: <native_drawing/drawing_filter.h>

**Library**: libnative_drawing.so

**System capability**: SystemCapability.Graphic.Graphic2D.NativeDrawing

**Since**: 11

**Related module**: [Drawing](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing)

#### Summary

#### Functions

| Name | Description |
| --- | --- |
| [OH_Drawing_Filter* OH_Drawing_FilterCreate(void)](#oh_drawing_filtercreate) | Creates an **OH_Drawing_Filter** object. |
| [void OH_Drawing_FilterSetImageFilter(OH_Drawing_Filter* filter, OH_Drawing_ImageFilter* imageFilter)](#oh_drawing_filtersetimagefilter) | Sets an **OH_Drawing_ImageFilter** object for an **OH_Drawing_Filter** object. This API may return an error code. For details, call [OH_Drawing_ErrorCodeGet](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-error-code-h#oh_drawing_errorcodeget). If **filter** is NULL, **OH_DRAWING_ERROR_INVALID_PARAMETER** is returned. |
| [void OH_Drawing_FilterSetMaskFilter(OH_Drawing_Filter* filter, OH_Drawing_MaskFilter* maskFilter)](#oh_drawing_filtersetmaskfilter) | Sets an **OH_Drawing_MaskFilter** object for an **OH_Drawing_Filter** object. This API may return an error code. For details, call [OH_Drawing_ErrorCodeGet](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-error-code-h#oh_drawing_errorcodeget). If **filter** is NULL, **OH_DRAWING_ERROR_INVALID_PARAMETER** is returned. |
| [void OH_Drawing_FilterSetColorFilter(OH_Drawing_Filter* filter, OH_Drawing_ColorFilter* colorFilter)](#oh_drawing_filtersetcolorfilter) | Sets an **OH_Drawing_ColorFilter** object for an **OH_Drawing_Filter** object. This API may return an error code. For details, call [OH_Drawing_ErrorCodeGet](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-error-code-h#oh_drawing_errorcodeget). If **filter** is NULL, **OH_DRAWING_ERROR_INVALID_PARAMETER** is returned. |
| [void OH_Drawing_FilterGetColorFilter(OH_Drawing_Filter* filter, OH_Drawing_ColorFilter* colorFilter)](#oh_drawing_filtergetcolorfilter) | Obtains an **OH_Drawing_ColorFilter** object from an **OH_Drawing_Filter** object. This API may return an error code. For details, call [OH_Drawing_ErrorCodeGet](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-error-code-h#oh_drawing_errorcodeget). If either **filter** or **colorFilter** is NULL, **OH_DRAWING_ERROR_INVALID_PARAMETER** is returned. |
| [void OH_Drawing_FilterDestroy(OH_Drawing_Filter* filter)](#oh_drawing_filterdestroy) | Destroys a filter object and reclaims the memory occupied by the object. |

#### Function Description

#### OH_Drawing_FilterCreate()

```
OH_Drawing_Filter* OH_Drawing_FilterCreate(void)
```

**Description**

Creates an **OH_Drawing_Filter** object.

**System capability**: SystemCapability.Graphic.Graphic2D.NativeDrawing

**Since**: 11

**Return value**

| Type | Description |
| --- | --- |
| [OH_Drawing_Filter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-filter)* | Returns the pointer to the **OH_Drawing_Filter** object created. |

#### OH_Drawing_FilterSetImageFilter()

```
void OH_Drawing_FilterSetImageFilter(OH_Drawing_Filter* filter, OH_Drawing_ImageFilter* imageFilter)
```

**Description**

Sets an **OH_Drawing_ImageFilter** object for an **OH_Drawing_Filter** object.

This API may return an error code. For details, call [OH_Drawing_ErrorCodeGet](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-error-code-h#oh_drawing_errorcodeget).

If **filter** is NULL, **OH_DRAWING_ERROR_INVALID_PARAMETER** is returned.

**System capability**: SystemCapability.Graphic.Graphic2D.NativeDrawing

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OH_Drawing_Filter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-filter)* filter | Pointer to an [OH_Drawing_Filter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-filter) object. |
| [OH_Drawing_ImageFilter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-imagefilter)* imageFilter | Pointer to an [OH_Drawing_ImageFilter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-imagefilter) object. If NULL is passed in, the image filter effect of the object will be cleared. |

#### OH_Drawing_FilterSetMaskFilter()

```
void OH_Drawing_FilterSetMaskFilter(OH_Drawing_Filter* filter, OH_Drawing_MaskFilter* maskFilter)
```

**Description**

Sets an **OH_Drawing_MaskFilter** object for an **OH_Drawing_Filter** object.

This API may return an error code. For details, call [OH_Drawing_ErrorCodeGet](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-error-code-h#oh_drawing_errorcodeget).

If **filter** is NULL, **OH_DRAWING_ERROR_INVALID_PARAMETER** is returned.

**System capability**: SystemCapability.Graphic.Graphic2D.NativeDrawing

**Since**: 11

**Parameters**

| Name | Description |
| --- | --- |
| [OH_Drawing_Filter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-filter)* filter | Pointer to an [OH_Drawing_Filter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-filter) object. |
| [OH_Drawing_MaskFilter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-maskfilter)* maskFilter | Pointer to an [OH_Drawing_MaskFilter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-maskfilter) object. If NULL is passed in, the mask filter effect of the object will be cleared. |

#### OH_Drawing_FilterSetColorFilter()

```
void OH_Drawing_FilterSetColorFilter(OH_Drawing_Filter* filter, OH_Drawing_ColorFilter* colorFilter)
```

**Description**

Sets an **OH_Drawing_ColorFilter** object for an **OH_Drawing_Filter** object.

This API may return an error code. For details, call [OH_Drawing_ErrorCodeGet](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-error-code-h#oh_drawing_errorcodeget).

If **filter** is NULL, **OH_DRAWING_ERROR_INVALID_PARAMETER** is returned.

**System capability**: SystemCapability.Graphic.Graphic2D.NativeDrawing

**Since**: 11

**Parameters**

| Name | Description |
| --- | --- |
| [OH_Drawing_Filter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-filter)* filter | Pointer to an [OH_Drawing_Filter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-filter) object. |
| [OH_Drawing_ColorFilter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-colorfilter)* colorFilter | Pointer to an [OH_Drawing_ColorFilter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-colorfilter) object. If NULL is passed in, the color filter effect of the object will be cleared. |

#### OH_Drawing_FilterGetColorFilter()

```
void OH_Drawing_FilterGetColorFilter(OH_Drawing_Filter* filter, OH_Drawing_ColorFilter* colorFilter)
```

**Description**

Obtains an **OH_Drawing_ColorFilter** object from an **OH_Drawing_Filter** object.

This API may return an error code. For details, call [OH_Drawing_ErrorCodeGet](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-error-code-h#oh_drawing_errorcodeget).

If either **filter** or **colorFilter** is NULL, **OH_DRAWING_ERROR_INVALID_PARAMETER** is returned.

**System capability**: SystemCapability.Graphic.Graphic2D.NativeDrawing

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OH_Drawing_Filter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-filter)* filter | Pointer to an [OH_Drawing_Filter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-filter) object. |
| [OH_Drawing_ColorFilter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-colorfilter)* colorFilter | Pointer to an [OH_Drawing_ColorFilter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-colorfilter) object. |

#### OH_Drawing_FilterDestroy()

```
void OH_Drawing_FilterDestroy(OH_Drawing_Filter* filter)
```

**Description**

Destroys the filter object and reclaims the memory occupied by the object.

**System capability**: SystemCapability.Graphic.Graphic2D.NativeDrawing

**Since**: 11

**Parameters**

| Name | Description |
| --- | --- |
| [OH_Drawing_Filter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-filter)* filter | Pointer to an [OH_Drawing_Filter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-filter) object. |

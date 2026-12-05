---
title: "drawing_sampling_options.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-sampling-options-h
fileName: capi-drawing-sampling-options-h
lang: en
section: "Guides and API references > API references > Graphics > ArkGraphics 2D > C APIs > Header Files"
updated: "2026-12-02 11:53:47"
---
# drawing_sampling_options.h

#### Overview

The file defines the functions related to sampling, which are used to sample images such as pictures or textures.

This module uses a single-thread model, and the caller must manage thread safety and context state switching.

**File to include**: <native_drawing/drawing_sampling_options.h>

**Library**: libnative_drawing.so

**System capability**: SystemCapability.Graphic.Graphic2D.NativeDrawing

**Since**: 12

**Related module**: [Drawing](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing)

#### Summary

#### Enumerated value

| Name | typedef Keyword | Description |
| --- | --- | --- |
| [OH_Drawing_FilterMode](#oh_drawing_filtermode) | OH_Drawing_FilterMode | Defines an enum for the filter modes. |
| [OH_Drawing_MipmapMode](#oh_drawing_mipmapmode) | OH_Drawing_MipmapMode | Defines an enum for the mipmap modes. |

#### Functions

| Name | Description |
| --- | --- |
| [OH_Drawing_SamplingOptions* OH_Drawing_SamplingOptionsCreate(OH_Drawing_FilterMode filterMode,OH_Drawing_MipmapMode mipmapMode)](#oh_drawing_samplingoptionscreate) | Creates an **OH_Drawing_SamplingOptions** object. This API may return an error code. For details, call [OH_Drawing_ErrorCodeGet](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-error-code-h#oh_drawing_errorcodeget). If **mipmapMode** is not set to one of the enumerated values, **OH_DRAWING_ERROR_PARAMETER_OUT_OF_RANGE** is returned. |
| [OH_Drawing_SamplingOptions* OH_Drawing_SamplingOptionsCopy(OH_Drawing_SamplingOptions* samplingOptions)](#oh_drawing_samplingoptionscopy) | Creates a copy of an [OH_Drawing_SamplingOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-samplingoptions) object. This API may return an error code. For details, call [OH_Drawing_ErrorCodeGet](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-error-code-h#oh_drawing_errorcodeget). If **samplingOptions** is NULL, **OH_DRAWING_ERROR_INVALID_PARAMETER** is returned. |
| [void OH_Drawing_SamplingOptionsDestroy(OH_Drawing_SamplingOptions* samplingOptions)](#oh_drawing_samplingoptionsdestroy) | Destroys the sampling options object and reclaims the memory occupied by the object. |

#### Enum Description

#### OH_Drawing_FilterMode

```
enum OH_Drawing_FilterMode
```

**Description**

Defines an enum for the filter modes.

**Since**: 12

| Value | Description |
| --- | --- |
| FILTER_MODE_NEAREST | Nearest filter mode. |
| FILTER_MODE_LINEAR | Linear filter mode. |

#### OH_Drawing_MipmapMode

```
enum OH_Drawing_MipmapMode
```

**Description**

Defines an enum for the mipmap modes.

**Since**: 12

| Value | Description |
| --- | --- |
| MIPMAP_MODE_NONE | Mipmap level ignored. |
| MIPMAP_MODE_NEAREST | Nearest sampling from two adjacent mipmap levels. |
| MIPMAP_MODE_LINEAR | Linear interpolation sampling between two adjacent mipmap levels. |

#### Function Description

#### OH_Drawing_SamplingOptionsCreate()

```
OH_Drawing_SamplingOptions* OH_Drawing_SamplingOptionsCreate(OH_Drawing_FilterMode filterMode,OH_Drawing_MipmapMode mipmapMode)
```

**Description**

Creates an **OH_Drawing_SamplingOptions** object.

This API may return an error code. For details, call [OH_Drawing_ErrorCodeGet](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-error-code-h#oh_drawing_errorcodeget).

If **mipmapMode** is not set to one of the enumerated values, **OH_DRAWING_ERROR_PARAMETER_OUT_OF_RANGE** is returned.

**System capability**: SystemCapability.Graphic.Graphic2D.NativeDrawing

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OH_Drawing_FilterMode](#oh_drawing_filtermode) filterMode | Filter sampling mode. |
| [OH_Drawing_MipmapMode](#oh_drawing_mipmapmode) mipmapMode | Mipmap mode. |

**Returns**

| Type | Description |
| --- | --- |
| [OH_Drawing_SamplingOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-samplingoptions)* | Returns a pointer to the created [OH_Drawing_SamplingOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-samplingoptions) object. |

#### OH_Drawing_SamplingOptionsCopy()

```
OH_Drawing_SamplingOptions* OH_Drawing_SamplingOptionsCopy(OH_Drawing_SamplingOptions* samplingOptions)
```

**Description**

Creates a copy of an [OH_Drawing_SamplingOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-samplingoptions) object.

This API may return an error code. For details, call [OH_Drawing_ErrorCodeGet](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-error-code-h#oh_drawing_errorcodeget).

If **samplingOptions** is NULL, **OH_DRAWING_ERROR_INVALID_PARAMETER** is returned.

**System capability**: SystemCapability.Graphic.Graphic2D.NativeDrawing

**Since**: 20

**Parameters**

| Name | Description |
| --- | --- |
| [OH_Drawing_SamplingOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-samplingoptions)* samplingOptions | Pointer to the [OH_Drawing_SamplingOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-samplingoptions) object. |

**Returns**

| Type | Description |
| --- | --- |
| OH_Drawing_SamplingOptions* | Returns a pointer to the created [OH_Drawing_SamplingOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-samplingoptions) object copy. If NULL is returned, the creation fails. The possible failure cause is that no memory is available or **samplingOptions** is NULL. |

#### OH_Drawing_SamplingOptionsDestroy()

```
void OH_Drawing_SamplingOptionsDestroy(OH_Drawing_SamplingOptions* samplingOptions)
```

**Description**

Destroys the sampling options object and reclaims the memory occupied by the object.

**System capability**: SystemCapability.Graphic.Graphic2D.NativeDrawing

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OH_Drawing_SamplingOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-samplingoptions)* samplingOptions | Pointer to the [OH_Drawing_SamplingOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-samplingoptions) object. |

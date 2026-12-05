---
title: "drawing_shadow_layer.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-shadow-layer-h
fileName: capi-drawing-shadow-layer-h
lang: en
section: "Guides and API references > API references > Graphics > ArkGraphics 2D > C APIs > Header Files"
updated: "2026-12-02 11:53:47"
---
# drawing_shadow_layer.h

#### Overview

Declares functions related to the shadow layer object in the drawing module.

This module adopts a single-thread model policy, and the caller must manage thread safety and context state switching.

**File to include**: <native_drawing/drawing_shadow_layer.h>

**Library**: libnative_drawing.so

**System capability**: SystemCapability.Graphic.Graphic2D.NativeDrawing

**Since**: 12

**Related module**: [Drawing](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing)

#### Summary

#### Functions

| Name | Description |
| --- | --- |
| [OH_Drawing_ShadowLayer* OH_Drawing_ShadowLayerCreate(float blurRadius, float x, float y, uint32_t color)](#oh_drawing_shadowlayercreate) | Creates an **OH_Drawing_ShadowLayer** object. This API may return an error code. For details, call [OH_Drawing_ErrorCodeGet](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-error-code-h#oh_drawing_errorcodeget). If **blurRadius** is less than or equal to 0, **OH_DRAWING_ERROR_PARAMETER_OUT_OF_RANGE** is returned. |
| [void OH_Drawing_ShadowLayerDestroy(OH_Drawing_ShadowLayer* shadowLayer)](#oh_drawing_shadowlayerdestroy) | Destroys an **OH_Drawing_ShadowLayer** object and reclaims the memory occupied by the object. |

#### Function Description

#### OH_Drawing_ShadowLayerCreate()

```
OH_Drawing_ShadowLayer* OH_Drawing_ShadowLayerCreate(float blurRadius, float x, float y, uint32_t color)
```

**Description**

Creates an **OH_Drawing_ShadowLayer** object.

This API may return an error code. For details, call [OH_Drawing_ErrorCodeGet](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-error-code-h#oh_drawing_errorcodeget).

If **blurRadius** is less than or equal to 0, **OH_DRAWING_ERROR_PARAMETER_OUT_OF_RANGE** is returned.

**System capability**: SystemCapability.Graphic.Graphic2D.NativeDrawing

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| float blurRadius | Radius of the shadow layer. The value must be greater than 0. |
| float x | Offset on the X axis. |
| float y | Offset on the Y axis. |
| uint32_t color | Color of the shadow. |

**Returns**

| Type | Description |
| --- | --- |
| [OH_Drawing_ShadowLayer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-shadowlayer)* | Returns the pointer to the **OH_Drawing_ShadowLayer** object created. |

#### OH_Drawing_ShadowLayerDestroy()

```
void OH_Drawing_ShadowLayerDestroy(OH_Drawing_ShadowLayer* shadowLayer)
```

**Description**

Destroys an **OH_Drawing_ShadowLayer** object and reclaims the memory occupied by the object.

**System capability**: SystemCapability.Graphic.Graphic2D.NativeDrawing

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OH_Drawing_ShadowLayer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-shadowlayer)* shadowLayer | Pointer to the shadow layer. |

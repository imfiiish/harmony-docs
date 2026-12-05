---
title: "effect_filter.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-effect-filter-h
fileName: capi-effect-filter-h
lang: en
section: "Guides and API references > API references > Graphics > ArkGraphics 2D > C APIs > Header Files"
updated: "2026-12-02 11:53:48"
---
# effect_filter.h

#### Overview

This file declares the APIs of an image effect filter.

**File to import**: <native_effect/effect_filter.h>

**Library**: libnative_effect.so

**System capability**: SystemCapability.Multimedia.Image.Core

**Since**: 12

**Related module**: [effectKit](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-effectkit)

#### Summary

#### Functions

| Name | Description |
| --- | --- |
| [EffectErrorCode OH_Filter_CreateEffect(OH_PixelmapNative* pixelmap, OH_Filter** filter)](#oh_filter_createeffect) | Creates an **OH_Filter** object. |
| [EffectErrorCode OH_Filter_Release(OH_Filter* filter)](#oh_filter_release) | Releases an **OH_Filter** object. |
| [EffectErrorCode OH_Filter_Blur(OH_Filter* filter, float radius)](#oh_filter_blur) | Creates the frosted glass effect and adds it to a filter. |
| [EffectErrorCode OH_Filter_BlurWithTileMode(OH_Filter* filter, float radius, EffectTileMode tileMode)](#oh_filter_blurwithtilemode) | Creates the frosted glass effect and adds it to a filter. It supports the tiling mode of the shader effect. |
| [EffectErrorCode OH_Filter_Brighten(OH_Filter* filter, float brightness)](#oh_filter_brighten) | Creates the brightening effect and adds it to a filter. |
| [EffectErrorCode OH_Filter_GrayScale(OH_Filter* filter)](#oh_filter_grayscale) | Creates the grayscale effect and adds it to a filter. |
| [EffectErrorCode OH_Filter_Invert(OH_Filter* filter)](#oh_filter_invert) | Creates the inverted color effect and adds it to a filter. |
| [EffectErrorCode OH_Filter_SetColorMatrix(OH_Filter* filter, OH_Filter_ColorMatrix* matrix)](#oh_filter_setcolormatrix) | Creates a custom effect through a matrix and adds it to a filter. |
| [EffectErrorCode OH_Filter_GetEffectPixelMap(OH_Filter* filter, OH_PixelmapNative** pixelmap)](#oh_filter_geteffectpixelmap) | Obtains the PixelMap used to create a filter. |

#### Function Description

#### OH_Filter_CreateEffect()

```
EffectErrorCode OH_Filter_CreateEffect(OH_PixelmapNative* pixelmap, OH_Filter** filter)
```

**Description**

Creates an **OH_Filter** object.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OH_PixelmapNative](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-pixelmapnative)* pixelmap | Pointer to the PixelMap. |
| [OH_Filter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-effectkit-oh-filter)** filter | Double pointer to the filter created. |

**Returns**

| Type | Description |
| --- | --- |
| [EffectErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-effect-types-h#effecterrorcode) | Returns a status code. For details, see [EffectErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-effect-types-h#effecterrorcode). |

#### OH_Filter_Release()

```
EffectErrorCode OH_Filter_Release(OH_Filter* filter)
```

**Description**

Releases an **OH_Filter** object.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OH_Filter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-effectkit-oh-filter)* filter | Pointer to the filter. |

**Returns**

| Type | Description |
| --- | --- |
| [EffectErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-effect-types-h#effecterrorcode) | Returns a status code. For details, see [EffectErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-effect-types-h#effecterrorcode). |

#### OH_Filter_Blur()

```
EffectErrorCode OH_Filter_Blur(OH_Filter* filter, float radius)
```

**Description**

Creates the frosted glass effect and adds it to a filter.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OH_Filter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-effectkit-oh-filter)* filter | Pointer to the filter. |
| float radius | Blur radius of the frosted glass effect, in px. |

**Returns**

| Type | Description |
| --- | --- |
| [EffectErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-effect-types-h#effecterrorcode) | Returns a status code. For details, see [EffectErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-effect-types-h#effecterrorcode). |

#### OH_Filter_BlurWithTileMode()

```
EffectErrorCode OH_Filter_BlurWithTileMode(OH_Filter* filter, float radius, EffectTileMode tileMode)
```

**Description**

Creates the frosted glass effect and adds it to a filter. It supports the tiling mode of the shader effect.

**Since**: 14

**Parameters**

| Name | Description |
| --- | --- |
| [OH_Filter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-effectkit-oh-filter)* filter | Pointer to the filter. |
| float radius | Blur radius of the frosted glass effect, in px. |
| [EffectTileMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-effect-types-h#effecttilemode) tileMode | Tile mode of the shader effect. For details about the available options, see [EffectTileMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-effect-types-h#effecttilemode). |

**Returns**

| Type | Description |
| --- | --- |
| [EffectErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-effect-types-h#effecterrorcode) | Returns a status code. For details, see [EffectErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-effect-types-h#effecterrorcode). If the operation is successful, **EFFECT_SUCCESS** is returned. If a parameter is invalid, **EFFECT_BAD_PARAMETER** is returned. |

#### OH_Filter_Brighten()

```
EffectErrorCode OH_Filter_Brighten(OH_Filter* filter, float brightness)
```

**Description**

Creates the brightening effect and adds it to a filter.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OH_Filter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-effectkit-oh-filter)* filter | Pointer to the filter. |
| float brightness | Brightness value of the brightening effect, ranging from 0 to 1. When the value is 0, the image brightness remains unchanged. When the value is 1, the image becomes fully brightened. |

**Returns**

| Type | Description |
| --- | --- |
| [EffectErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-effect-types-h#effecterrorcode) | Returns a status code. For details, see [EffectErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-effect-types-h#effecterrorcode). |

#### OH_Filter_GrayScale()

```
EffectErrorCode OH_Filter_GrayScale(OH_Filter* filter)
```

**Description**

Creates the grayscale effect and adds it to a filter.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OH_Filter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-effectkit-oh-filter)* filter | Pointer to the filter. |

**Returns**

| Type | Description |
| --- | --- |
| [EffectErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-effect-types-h#effecterrorcode) | Returns a status code. For details, see [EffectErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-effect-types-h#effecterrorcode). |

#### OH_Filter_Invert()

```
EffectErrorCode OH_Filter_Invert(OH_Filter* filter)
```

**Description**

Creates the inverted color effect and adds it to a filter.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OH_Filter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-effectkit-oh-filter)* filter | Pointer to the filter. |

**Returns**

| Type | Description |
| --- | --- |
| [EffectErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-effect-types-h#effecterrorcode) | Returns a status code. For details, see [EffectErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-effect-types-h#effecterrorcode). |

#### OH_Filter_SetColorMatrix()

```
EffectErrorCode OH_Filter_SetColorMatrix(OH_Filter* filter, OH_Filter_ColorMatrix* matrix)
```

**Description**

Creates a custom effect through a matrix and adds it to a filter.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OH_Filter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-effectkit-oh-filter)* filter | Pointer to the filter. |
| [OH_Filter_ColorMatrix](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-effectkit-oh-filter-colormatrix)* matrix | Custom [OH_Filter_ColorMatrix](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-effectkit-oh-filter-colormatrix) used to create the filter. |

**Returns**

| Type | Description |
| --- | --- |
| [EffectErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-effect-types-h#effecterrorcode) | Returns a status code. For details, see [EffectErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-effect-types-h#effecterrorcode). |

#### OH_Filter_GetEffectPixelMap()

```
EffectErrorCode OH_Filter_GetEffectPixelMap(OH_Filter* filter, OH_PixelmapNative** pixelmap)
```

**Description**

Obtains the PixelMap used to create a filter.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OH_Filter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-effectkit-oh-filter)* filter | Pointer to the filter. |
| [OH_PixelmapNative](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-pixelmapnative)** pixelmap | Double pointer to the PixelMap obtained. |

**Returns**

| Type | Description |
| --- | --- |
| [EffectErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-effect-types-h#effecterrorcode) | Returns a status code. For details, see [EffectErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-effect-types-h#effecterrorcode). |

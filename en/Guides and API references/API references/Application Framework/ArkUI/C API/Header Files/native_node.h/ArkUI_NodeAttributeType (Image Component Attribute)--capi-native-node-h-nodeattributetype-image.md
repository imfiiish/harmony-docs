---
title: "ArkUI_NodeAttributeType (Image Component Attribute)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-node-h-nodeattributetype-image
fileName: capi-native-node-h-nodeattributetype-image
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > C API > Header Files > native_node.h"
updated: "2026-12-02 12:00:18"
---
# ArkUI_NodeAttributeType (Image Component Attribute)

```
enum ArkUI_NodeAttributeType
```

#### Overview

Enumerates the attribute types that can be set by ArkUI on the native side for image components including **Image** and **ImageAnimator**.

**Since**: 12

**Related module**: [ArkUI_NativeModule](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule)

**Header file**: [native_node.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-node-h)

#### NODE_IMAGE_SRC

```
NODE_IMAGE_SRC = MAX_NODE_SCOPE_NUM * ARKUI_NODE_IMAGE = 4000
```

Image address for the [Image](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-image) component. This attribute can be set, reset, and obtained as required through APIs.

The format of the [ArkUI_AttributeItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-attributeitem) parameter for setting the attribute and the format of the return value **ArkUI_AttributeItem** are as follows.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| .string | Image address. |
| .object | **PixelMap** object. The parameter type is [ArkUI_DrawableDescriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-drawabledescriptor). Either **.object** or **.string** must be set. |

**Returns**

| Type | Description |
| --- | --- |
| .string | Image address. |
| .object | **PixelMap** object. The parameter type is [ArkUI_DrawableDescriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-drawabledescriptor). |

#### NODE_IMAGE_OBJECT_FIT

```
NODE_IMAGE_OBJECT_FIT = 4001
```

How the image is resized to fit its container. This attribute can be set, reset, and obtained as required through APIs.

The format of the [ArkUI_AttributeItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-attributeitem) parameter for setting the attribute and the format of the return value **ArkUI_AttributeItem** are as follows.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| .value[0].i32 | Image filling effect. The value is an enumerated value of [ArkUI_ObjectFit](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-h#arkui_objectfit). |

**Returns**

| Type | Description |
| --- | --- |
| .value[0].i32 | Image filling effect. The value is an enumerated value of [ArkUI_ObjectFit](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-h#arkui_objectfit). |

#### NODE_IMAGE_INTERPOLATION

```
NODE_IMAGE_INTERPOLATION = 4002
```

Interpolation effect of the image. This attribute can be set, reset, and obtained as required through APIs.

The format of the [ArkUI_AttributeItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-attributeitem) parameter for setting the attribute and the format of the return value **ArkUI_AttributeItem** are as follows.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| .value[0].i32 | Interpolation effect. The value is an enumerated value of [ArkUI_ImageInterpolation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-h#arkui_imageinterpolation). |

**Returns**

| Type | Description |
| --- | --- |
| .value[0].i32 | Interpolation effect. The value is an enumerated value of [ArkUI_ImageInterpolation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-h#arkui_imageinterpolation). |

#### NODE_IMAGE_OBJECT_REPEAT

```
NODE_IMAGE_OBJECT_REPEAT = 4003
```

How the image is repeated. This attribute can be set, reset, and obtained as required through APIs.

The format of the [ArkUI_AttributeItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-attributeitem) parameter for setting the attribute and the format of the return value **ArkUI_AttributeItem** are as follows.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| .value[0].i32 | Image repetition style. The value is an enumerated value of [ArkUI_ImageRepeat](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-h#arkui_imagerepeat). |

**Returns**

| Type | Description |
| --- | --- |
| .value[0].i32 | Image repetition style. The value is an enumerated value of [ArkUI_ImageRepeat](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-h#arkui_imagerepeat). |

#### NODE_IMAGE_COLOR_FILTER

```
NODE_IMAGE_COLOR_FILTER = 4004
```

Color filter of the image. This attribute can be set, reset, and obtained as required through APIs.

The format of the [ArkUI_AttributeItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-attributeitem) parameter for setting the attribute and the format of the return value **ArkUI_AttributeItem** are as follows.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| .value[0].f32 to .value[19].f32 | Filter matrix array. |
| .size | 5 x 4 filter array size. |
| .object | Color filter pointer. The parameter type is **OH_Drawing_ColorFilter**. Either **.object** or **.size** must be set. |

**Returns**

| Type | Description |
| --- | --- |
| .value[0].f32 to .value[19].f32 | Filter matrix array. |
| .size | 5 x 4 filter array size. |
| .object | Color filter pointer. The parameter type is **OH_Drawing_ColorFilter**. |

#### NODE_IMAGE_AUTO_RESIZE

```
NODE_IMAGE_AUTO_RESIZE = 4005
```

Auto resize attribute, which can be set, reset, and obtained as required through APIs.

The format of the [ArkUI_AttributeItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-attributeitem) parameter for setting the attribute and the format of the return value **ArkUI_AttributeItem** are as follows.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| .value[0].i32 | Whether to enable auto resize. The default value is **false**. **true** to enable; **false** otherwise. |

**Returns**

| Type | Description |
| --- | --- |
| .value[0].i32 | Whether auto resize is enabled. |

#### NODE_IMAGE_ALT

```
NODE_IMAGE_ALT = 4006
```

Placeholder image address attribute, which can be set, reset, and obtained as required through APIs.

The format of the [ArkUI_AttributeItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-attributeitem) parameter for setting the attribute and the format of the return value **ArkUI_AttributeItem** are as follows.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| .string | Address of the placeholder image. |
| .object | **PixelMap** object. The parameter type is [ArkUI_DrawableDescriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-drawabledescriptor). Either **.object** or **.string** must be set. Network images are not supported. |

**Returns**

| Type | Description |
| --- | --- |
| .string | Address of the placeholder image. |
| .object | **PixelMap** object. The parameter type is [ArkUI_DrawableDescriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-drawabledescriptor). |

#### NODE_IMAGE_DRAGGABLE

```
NODE_IMAGE_DRAGGABLE = 4007
```

Whether the image is draggable. This attribute can be set, reset, and obtained as required through APIs.

The format of the [ArkUI_AttributeItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-attributeitem) parameter for setting the attribute and the format of the return value **ArkUI_AttributeItem** are as follows.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| .value[0].i32 | Whether the image is draggable. The value **true** means that the image is draggable. |

**Returns**

| Type | Description |
| --- | --- |
| .value[0].i32 | Whether the image is draggable. |

#### NODE_IMAGE_RENDER_MODE

```
NODE_IMAGE_RENDER_MODE = 4008
```

Image rendering mode. This attribute can be set, reset, and obtained as required through APIs.

The format of the [ArkUI_AttributeItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-attributeitem) parameter for setting the attribute and the format of the return value **ArkUI_AttributeItem** are as follows.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| .value[0].i32 | Image rendering mode. The value is an enumerated value of [ArkUI_ImageRenderMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-h#arkui_imagerendermode). |

**Returns**

| Type | Description |
| --- | --- |
| .value[0].i32 | Image rendering mode. The value is an enumerated value of [ArkUI_ImageRenderMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-h#arkui_imagerendermode). |

#### NODE_IMAGE_FIT_ORIGINAL_SIZE

```
NODE_IMAGE_FIT_ORIGINAL_SIZE = 4009
```

Whether the display size of an image follows the original size of the image source. This attribute can be set, reset, and obtained as required through APIs.

The format of the [ArkUI_AttributeItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-attributeitem) parameter for setting the attribute and the format of the return value **ArkUI_AttributeItem** are as follows.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| .value[0].i32 | Whether the display size of an image follows the original size of the image source. The value **1** indicates that the display size of an image follows the original size of the image source, and the value **0** indicates the opposite. The default value is **0**. |

**Returns**

| Type | Description |
| --- | --- |
| .value[0].i32 | Whether the display size of an image follows the original size of the image source. The value **1** indicates that the display size of an image follows the original size of the image source, and the value **0** indicates the opposite. |

#### NODE_IMAGE_FILL_COLOR

```
NODE_IMAGE_FILL_COLOR = 4010
```

Fill color to be superimposed on the image. This attribute can be set, reset, and obtained as required through APIs.

The format of the [ArkUI_AttributeItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-attributeitem) parameter for setting the attribute and the format of the return value **ArkUI_AttributeItem** are as follows.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| .value[0].u32 | Fill color, in 0xARGB format, for example, **0xFFFF0000** indicates red. |

**Returns**

| Type | Description |
| --- | --- |
| .value[0].u32 | Fill color, in 0xARGB format. |

#### NODE_IMAGE_RESIZABLE

```
NODE_IMAGE_RESIZABLE = 4011
```

Resizable image options.

The format of the [ArkUI_AttributeItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-attributeitem) parameter for setting the attribute and the format of the return value **ArkUI_AttributeItem** are as follows.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| .value[0].f32 | Fixed distance (unchanged during stretching) from the left edge of the image. The unit is vp. |
| .value[1].f32 | Fixed distance (unchanged during stretching) from the top edge of the image. The unit is vp. |
| .value[2].f32 | Fixed distance (unchanged during stretching) from the right edge of the image. The unit is vp. |
| .value[3].f32 | Fixed distance (unchanged during stretching) from the bottom edge of the image. The unit is vp. When this attribute is used together with **NODE_IMAGE_ANTIALIASED**, the **NODE_IMAGE_ANTIALIASED** attribute setting does not take effect. |
| .object | The parameter type is [OH_Drawing_Lattice](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-lattice). |

**Returns**

| Type | Description |
| --- | --- |
| .value[0].f32 | Fixed distance (unchanged during stretching) from the left edge of the image. The unit is vp. |
| .value[1].f32 | Fixed distance (unchanged during stretching) from the top edge of the image. The unit is vp. |
| .value[2].f32 | Fixed distance (unchanged during stretching) from the right edge of the image. The unit is vp. |
| .value[3].f32 | Fixed distance (unchanged during stretching) from the bottom edge of the image. The unit is vp. |
| .object | The parameter type is [OH_Drawing_Lattice](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-drawing-lattice). |

#### NODE_IMAGE_SYNC_LOAD

```
NODE_IMAGE_SYNC_LOAD = 4012
```

Synchronous image loading attribute, which can be set, reset, and obtained as required through APIs.

The [NODE_IMAGE_ALT](#node_image_alt) placeholder image is always loaded asynchronously, and **syncLoad** does not take effect on it.

The format of the [ArkUI_AttributeItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-attributeitem) parameter for setting the attribute and the format of the return value **ArkUI_AttributeItem** are as follows.

**Since**: 20

**Parameters**

| Name | Description |
| --- | --- |
| .value[0].i32 | Whether to load the image synchronously. The default value is **false**. **true**: Load the image synchronously. **false**: Load the image asynchronously. |

**Returns**

| Type | Description |
| --- | --- |
| .value[0].i32 | Whether the image is loaded synchronously. |

#### NODE_IMAGE_SOURCE_SIZE

```
NODE_IMAGE_SOURCE_SIZE = 4013
```

Decoding size of the image. This attribute works only when the target size is smaller than the source size. This attribute can be set, reset, and obtained as required through APIs.

The format of the [ArkUI_AttributeItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-attributeitem) parameter for setting the attribute and the format of the return value **ArkUI_AttributeItem** are as follows.

**Since**: 21

**Parameters**

| Name | Description |
| --- | --- |
| .value[0].i32 | Width for image decoding, in px. |
| .value[1].i32 | Height for image decoding, in px. If the value of any parameter is less than or equal to 0, the attribute setting fails and [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) is returned, indicating a parameter error. |

**Returns**

| Type | Description |
| --- | --- |
| .value[0].i32 | Width for image decoding, in px. |
| .value[1].i32 | Height for image decoding, in px. |

#### NODE_IMAGE_IMAGE_MATRIX

```
NODE_IMAGE_IMAGE_MATRIX = 4014
```

Transformation matrix of the image. This attribute can be set, reset, and obtained as required through APIs. Affine image transformation can be implemented using floating-point numbers.

The format of the [ArkUI_AttributeItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-attributeitem) parameter for setting the attribute and the format of the return value **ArkUI_AttributeItem** are as follows.

**Since**: 21

**Parameters**

| Name | Description |
| --- | --- |
| .value[0...15].f32 | 4 x 4 matrix represented by a floating-point array with a length of 16. If the number of parameters is less than 16, the attribute setting fails, and [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) is returned. If the number of parameters exceeds 16, only the first 16 data entries are used. |

**Returns**

| Type | Description |
| --- | --- |
| .value[0...15].f32 | 4 x 4 matrix represented by a floating-point array with a length of 16. |

#### NODE_IMAGE_MATCH_TEXT_DIRECTION

```
NODE_IMAGE_MATCH_TEXT_DIRECTION = 4015
```

Whether the image follows the system language direction, displaying a mirrored effect in a right-to-left (RTL) language environments. This attribute can be set, reset, and obtained as required through APIs.

The format of the [ArkUI_AttributeItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-attributeitem) parameter for setting the attribute and the format of the return value **ArkUI_AttributeItem** are as follows.

**Since**: 21

**Parameters**

| Name | Description |
| --- | --- |
| .value[0].i32 | Whether the image follows the system language direction. The default value is **false**. **true**: The image follows the system language direction. **false**: The image does not follow the system language direction. |

**Returns**

| Type | Description |
| --- | --- |
| .value[0].i32 | Whether the image follows the system language direction. **true**: The image follows the system language direction. **false**: The image does not follow the system language direction. |

#### NODE_IMAGE_COPY_OPTION

```
NODE_IMAGE_COPY_OPTION = 4016
```

Image copy mode. This attribute can be set, reset, and obtained as required through APIs.

The format of the [ArkUI_AttributeItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-attributeitem) parameter for setting the attribute and the format of the return value **ArkUI_AttributeItem** are as follows.

**Since**: 21

**Parameters**

| Name | Description |
| --- | --- |
| .value[0].i32 | Image copy mode, specified using the [ArkUI_CopyOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-type-h#arkui_copyoptions) enum. The default value is **ARKUI_COPY_OPTIONS_NONE**. |

**Returns**

| Type | Description |
| --- | --- |
| .value[0].i32 | Image copy mode, specified using the [ArkUI_CopyOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-type-h#arkui_copyoptions) enum. |

#### NODE_IMAGE_ENABLE_ANALYZER

```
NODE_IMAGE_ENABLE_ANALYZER = 4017
```

Whether to enable the AI analyzer, which supports subject recognition, text recognition, and object lookup. This attribute can be set, reset, and obtained as required through APIs.

The format of the [ArkUI_AttributeItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-attributeitem) parameter for setting the attribute and the format of the return value **ArkUI_AttributeItem** are as follows.

**Since**: 21

**Parameters**

| Name | Description |
| --- | --- |
| .value[0].i32 | Whether to enable the AI analyzer for images. The default value is **false**. **true** to enable; **false** otherwise. |

**Returns**

| Type | Description |
| --- | --- |
| .value[0].i32 | Whether the AI analyzer for images. **true** indicates that the AI analyzer is enabled; **false** otherwise. |

#### NODE_IMAGE_DYNAMIC_RANGE_MODE

```
NODE_IMAGE_DYNAMIC_RANGE_MODE = 4018
```

Dynamic range attribute for image display, specifying the dynamic range mode for image rendering (for example, SDR/HDR). This attribute can be set, reset, and obtained as required through APIs. It is used to match the capabilities of the display device and ensure accurate presentation of image brightness and colors.

The format of the [ArkUI_AttributeItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-attributeitem) parameter for setting the attribute and the format of the return value **ArkUI_AttributeItem** are as follows.

**Since**: 21

**Parameters**

| Name | Description |
| --- | --- |
| .value[0].i32 | Dynamic range mode, specified using [ArkUI_DynamicRangeMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-h#arkui_dynamicrangemode). The default value is **ARKUI_DYNAMIC_RANGE_MODE_STANDARD**. |

**Returns**

| Type | Description |
| --- | --- |
| .value[0].i32 | Dynamic range mode, specified using [ArkUI_DynamicRangeMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-h#arkui_dynamicrangemode). |

#### NODE_IMAGE_HDR_BRIGHTNESS

```
NODE_IMAGE_HDR_BRIGHTNESS = 4019
```

Brightness attribute of the image in HDR mode, used to control brightness parameters for high dynamic range display. This attribute can be set, reset, and obtained as required through APIs. It is used to ensure accurate presentation of details in the bright and dark areas of HDR images.

The format of the [ArkUI_AttributeItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-attributeitem) parameter for setting the attribute and the format of the return value **ArkUI_AttributeItem** are as follows.

**Since**: 21

**Parameters**

| Name | Description |
| --- | --- |
| .value[0].f32 | Brightness value. The value range is [0, 1]. Values less than 0 or greater than 1.0 are clamped to 1. **0**: The image is displayed at SDR brightness. **1**: The image is displayed at the highest allowed HDR brightness. |

**Returns**

| Type | Description |
| --- | --- |
| .value[0].f32 | Brightness value. The value range is [0, 1]. |

#### NODE_IMAGE_ORIENTATION

```
NODE_IMAGE_ORIENTATION = 4020
```

Display orientation of the image content. This attribute can be set, reset, and obtained as required through APIs.

The format of the [ArkUI_AttributeItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-attributeitem) parameter for setting the attribute and the format of the return value **ArkUI_AttributeItem** are as follows.

**Since**: 21

**Parameters**

| Name | Description |
| --- | --- |
| .value[0].i32 | Expected image content display orientation, specified using [ArkUI_ImageRotateOrientation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-h#arkui_imagerotateorientation). The default value is **ARKUI_ORIENTATION_UP**. |

**Returns**

| Type | Description |
| --- | --- |
| .value[0].i32 | Expected image content display orientation, specified using [ArkUI_ImageRotateOrientation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-h#arkui_imagerotateorientation). |

#### NODE_IMAGE_SUPPORT_SVG2

```
NODE_IMAGE_SUPPORT_SVG2 = 4021
```

Whether to enable the new SVG parsing capability, which allows you to set the scope of SVG parsing functionality support. This attribute can be set, reset, and obtained as required through APIs. After the **Image** component is created, the value of this attribute cannot be dynamically changed.

The format of the [ArkUI_AttributeItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-attributeitem) parameter for setting the attribute and the format of the return value **ArkUI_AttributeItem** are as follows.

**Since**: 21

**Parameters**

| Name | Description |
| --- | --- |
| .value[0].i32 | Whether to enable the new SVG parsing capability. |

**Returns**

| Type | Description |
| --- | --- |
| .value[0].i32 | Whether the new SVG parsing capability is enabled. |

#### NODE_IMAGE_CONTENT_TRANSITION

```
NODE_IMAGE_CONTENT_TRANSITION = 4022
```

Transition effect when the image changes. This attribute can be set, reset, and obtained as required through APIs.

The format of the [ArkUI_AttributeItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-attributeitem) parameter for setting the attribute and the format of the return value **ArkUI_AttributeItem** are as follows.

**Since**: 21

**Parameters**

| Name | Description |
| --- | --- |
| .object | Custom transition animation. The parameter type is [ArkUI_ContentTransitionEffect](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-contenttransitioneffect). |

**Returns**

| Type | Description |
| --- | --- |
| .object | Custom transition animation. The parameter type is [ArkUI_ContentTransitionEffect](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-contenttransitioneffect). |

#### NODE_IMAGE_ALT_PLACEHOLDER

```
NODE_IMAGE_ALT_PLACEHOLDER = 4023
```

Placeholder image during the loading process. This attribute can be set, reset, and obtained as required through APIs.

The format of the [ArkUI_AttributeItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-attributeitem) parameter for setting the attribute and the format of the return value **ArkUI_AttributeItem** are as follows.

**Since**: 22

**Parameters**

| Name | Description |
| --- | --- |
| .string | Placeholder image address during the loading of the image component. |
| .object | **PixelMap** object. The parameter type is [ArkUI_DrawableDescriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-drawabledescriptor). Either **.object** or **.string** must be set. Network images are not supported. |

**Returns**

| Type | Description |
| --- | --- |
| .string | Placeholder image address during the loading of the image component. |
| .object | **PixelMap** object. The parameter type is [ArkUI_DrawableDescriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-drawabledescriptor). |

#### NODE_IMAGE_ALT_ERROR

```
NODE_IMAGE_ALT_ERROR = 4024
```

Placeholder image in the loading failure scenarios. This attribute can be set, reset, and obtained as required through APIs.

The format of the [ArkUI_AttributeItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-attributeitem) parameter for setting the attribute and the format of the return value **ArkUI_AttributeItem** are as follows.

**Since**: 22

**Parameters**

| Name | Description |
| --- | --- |
| .string | Placeholder image address in the loading failure scenarios. |
| .object | **PixelMap** object. The parameter type is [ArkUI_DrawableDescriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-drawabledescriptor). Either **.object** or **.string** must be set. Network images are not supported. |

**Returns**

| Type | Description |
| --- | --- |
| .string | Placeholder image address in the loading failure scenarios. |
| .object | **PixelMap** object. The parameter type is [ArkUI_DrawableDescriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-drawabledescriptor). |

#### NODE_IMAGE_ANTIALIASED

```
NODE_IMAGE_ANTIALIASED = 4025
```

Whether to enable anti-aliasing for the edges of a bitmap image. This attribute can be set, reset, and obtained as required through APIs.

The format of the [ArkUI_AttributeItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-attributeitem) parameter for setting the attribute and the format of the return value **ArkUI_AttributeItem** are as follows.

**Since**: 23

**Parameters**

| Name | Description |
| --- | --- |
| .value[0].i32 | Whether to enable anti-aliasing for the edges of a bitmap image. The default value is **false**. **true** to enable; **false** otherwise. This attribute does not take effect when used together with **NODE_IMAGE_RESIZABLE**. |

**Returns**

| Type | Description |
| --- | --- |
| .value[0].i32 | Whether anti-aliasing is enabled for the edges of a bitmap image. **true** means enabled; **false** otherwise. |

#### NODE_IMAGE_ANIMATOR_IMAGES

```
NODE_IMAGE_ANIMATOR_IMAGES = ARKUI_NODE_IMAGE_ANIMATOR * MAX_NODE_SCOPE_NUM = 19000
```

Image frame information set of the frame animation component. Dynamic update is not supported. This attribute can be set, reset, and obtained as required through APIs.

The format of the [ArkUI_AttributeItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-attributeitem) parameter for setting the attribute and the format of the return value **ArkUI_AttributeItem** are as follows.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| .size | Number of image frames. |
| .object | Image frame array. The parameter type is [ArkUI_ImageAnimatorFrameInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-imageanimatorframeinfo). |

**Returns**

| Type | Description |
| --- | --- |
| .size | Number of image frames. |
| .object | Image frame array. The parameter type is [ArkUI_ImageAnimatorFrameInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-imageanimatorframeinfo). |

#### NODE_IMAGE_ANIMATOR_STATE

```
NODE_IMAGE_ANIMATOR_STATE = 19001
```

Playback status of the frame-by-frame animation. This attribute can be set, reset, and obtained as required through APIs.

The format of the [ArkUI_AttributeItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-attributeitem) parameter for setting the attribute and the format of the return value **ArkUI_AttributeItem** are as follows.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| .value[0].i32 | Playback status of the frame-by-frame animation. The parameter type is [ArkUI_AnimationStatus](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-animator-h#arkui_animationstatus). The default state is initial. |

**Returns**

| Type | Description |
| --- | --- |
| .value[0].i32 | Playback status of the frame-by-frame animation. The parameter type is [ArkUI_AnimationStatus](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-animator-h#arkui_animationstatus). |

#### NODE_IMAGE_ANIMATOR_DURATION

```
NODE_IMAGE_ANIMATOR_DURATION = 19002
```

Playback duration of the frame-by-frame animation. This attribute does not take effect when a separate duration is set for any of the image frames. This attribute can be set, reset, and obtained as required through APIs.

The format of the [ArkUI_AttributeItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-attributeitem) parameter for setting the attribute and the format of the return value **ArkUI_AttributeItem** are as follows.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| .value[0].i32 | Playback duration, in milliseconds. The default value is **1000**. |

**Returns**

| Type | Description |
| --- | --- |
| .value[0].i32 | Playback duration, in milliseconds. The default value is **1000**. |

#### NODE_IMAGE_ANIMATOR_REVERSE

```
NODE_IMAGE_ANIMATOR_REVERSE = 19003
```

Playback direction of the frame-by-frame animation. This attribute can be set, reset, and obtained as required through APIs.

The format of the [ArkUI_AttributeItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-attributeitem) parameter for setting the attribute and the format of the return value **ArkUI_AttributeItem** are as follows.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| .value[0].i32 | Playback direction. The value **0** indicates that images are played from the first one to the last one, and **1** indicates that images are played from the last one to the first one. The default value is **0**. |

**Returns**

| Type | Description |
| --- | --- |
| .value[0].i32 | Playback direction. The value **0** indicates that images are played from the first one to the last one, and **1** indicates that images are played from the last one to the first one. |

#### NODE_IMAGE_ANIMATOR_FIXED_SIZE

```
NODE_IMAGE_ANIMATOR_FIXED_SIZE = 19004
```

Whether the image size is fixed at the component size. This attribute can be set, reset, and obtained as required through APIs.

The format of the [ArkUI_AttributeItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-attributeitem) parameter for setting the attribute and the format of the return value **ArkUI_AttributeItem** are as follows.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| .value[0].i32 | Whether the image size is fixed at the component size. The value **1** indicates that the image size is fixed at the component size. The value **0** indicates that the **width**, **height**, **top**, and **left** attributes of each image must be set separately. The default value is **1**. |

**Returns**

| Type | Description |
| --- | --- |
| .value[0].i32 | Whether the image size is fixed at the component size. The value **1** indicates that the image size is fixed at the component size. The value **0** indicates that the **width**, **height**, **top**, and **left** attributes of each image must be set separately. |

#### NODE_IMAGE_ANIMATOR_FILL_MODE

```
NODE_IMAGE_ANIMATOR_FILL_MODE = 19005
```

Status before and after execution of the frame-by-frame animation in the current playback direction. This attribute can be set, reset, and obtained as required through APIs.

The format of the [ArkUI_AttributeItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-attributeitem) parameter for setting the attribute and the format of the return value **ArkUI_AttributeItem** are as follows.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| .value[0].i32 | Status before and after execution of the frame-by-frame animation in the current playback direction. The parameter type is [ArkUI_AnimationFillMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-type-visual-h#arkui_animationfillmode). The default value is **ARKUI_ANIMATION_FILL_MODE_FORWARDS**. |

**Returns**

| Type | Description |
| --- | --- |
| .value[0].i32 | Status before and after execution of the frame-by-frame animation in the current playback direction. The parameter type is [ArkUI_AnimationFillMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-type-visual-h#arkui_animationfillmode). |

#### NODE_IMAGE_ANIMATOR_ITERATION

```
NODE_IMAGE_ANIMATOR_ITERATION = 19006
```

Number of times that the frame-by-frame animation is played. This attribute can be set, reset, and obtained as required through APIs.

The format of the [ArkUI_AttributeItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-attributeitem) parameter for setting the attribute and the format of the return value **ArkUI_AttributeItem** are as follows.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| .value[0].i32 | Number of times that the animation is played. |

**Returns**

| Type | Description |
| --- | --- |
| .value[0].i32 | Number of times that the animation is played. |

#### NODE_IMAGE_ANIMATOR_INTERPOLATION

```
NODE_IMAGE_ANIMATOR_INTERPOLATION = 19007
```

Interpolation effect for scaling frame images in the frame-by-frame animation. This attribute can be set, reset, and obtained as required through APIs.

The format of the [ArkUI_AttributeItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-attributeitem) parameter for setting the attribute and the format of the return value **ArkUI_AttributeItem** are as follows.

**Since**: 26.0.1

**Parameters**

| Name | Description |
| --- | --- |
| .value[0].i32 | Interpolation effect for scaling frame images. The parameter type is [ArkUI_ImageInterpolation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-h#arkui_imageinterpolation). The default value is **ARKUI_IMAGE_INTERPOLATION_LOW**. |

**Returns**

| Type | Description |
| --- | --- |
| .value[0].i32 | Interpolation effect for scaling frame images. The parameter type is [ArkUI_ImageInterpolation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-h#arkui_imageinterpolation). |

---
title: "ArkUI_NodeAttributeType (General Attribute)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-node-h-nodeattributetype-common
fileName: capi-native-node-h-nodeattributetype-common
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > C API > Header Files > native_node.h"
updated: "2026-12-02 11:59:33"
---
# ArkUI_NodeAttributeType (General Attribute)

```
enum ArkUI_NodeAttributeType
```

#### Overview

Enumerates the general attribute types that can be set by ArkUI on the native side.

**Since**: 12

**Related module**: [ArkUI_NativeModule](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule)

**Header file**: [native_node.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-node-h)

#### NODE_WIDTH

```
NODE_WIDTH = 0
```

Width attribute, which can be set, reset, and obtained as required through APIs.

The format of the [ArkUI_AttributeItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-attributeitem) parameter for setting the attribute and the format of the return value **ArkUI_AttributeItem** are as follows.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| .value[0].f32 | Width, in vp, used to set the component width. |

**Returns**

| Type | Description |
| --- | --- |
| .value[0].f32 | Width, in vp. |

#### NODE_HEIGHT

```
NODE_HEIGHT = 1
```

Height attribute, which can be set, reset, and obtained as required through APIs.

The format of the [ArkUI_AttributeItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-attributeitem) parameter for setting the attribute and the format of the return value **ArkUI_AttributeItem** are as follows.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| .value[0].f32 | Height, in vp, used to set the component height. Negative values are not supported. |

**Returns**

| Type | Description |
| --- | --- |
| .value[0].f32 | Height, in vp. |

#### NODE_BACKGROUND_COLOR

```
NODE_BACKGROUND_COLOR = 2
```

Background color attribute, which can be set, reset, and obtained as required through APIs.

The format of the [ArkUI_AttributeItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-attributeitem) parameter for setting the attribute and the format of the return value **ArkUI_AttributeItem** are as follows.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| .value[0].u32 | Background color, in 0xARGB format. For example, **0xFFFF0000** indicates red. |

**Returns**

| Type | Description |
| --- | --- |
| .value[0].u32 | Background color, in 0xARGB format. For example, **0xFFFF0000** indicates red. |

#### NODE_BACKGROUND_IMAGE

```
NODE_BACKGROUND_IMAGE = 3
```

Background image attribute, which can be set, reset, and obtained as required through APIs.

The format of the [ArkUI_AttributeItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-attributeitem) parameter for setting the attribute and the format of the return value **ArkUI_AttributeItem** are as follows.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| .string | Image address. In API version 22 and earlier versions, the value can be a network image resource address, local image resource address, Base64 string, or [PixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-pixelmap) resource, but cannot be the address of an animated image such as an [SVG](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-svg), GIF, or WebP image. In API version 23 and later versions, animated images of the WebP and GIF types are supported. Only the first frame of the animated image is displayed. Other types of animated images are not supported. |
| .value[0]?.i32 | Whether the image is repeated. This parameter is optional. The parameter type is [ArkUI_ImageRepeat](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-h#arkui_imagerepeat). The default value is **ARKUI_IMAGE_REPEAT_NONE**. |
| .object | **PixelMap** object. The parameter type is [ArkUI_DrawableDescriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-drawabledescriptor). Either **.object** or **.string** must be set. |

**Returns**

| Type | Description |
| --- | --- |
| .string | Image address. In API version 22 and earlier versions, the value can be a network image resource address, local image resource address, Base64 string, or [PixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-pixelmap) resource, but cannot be the address of an animated image such as an SVG, GIF, or WebP image. In API version 23 and later versions, animated images of the WebP and GIF types are supported. Only the first frame of the animated image is displayed. Other types of animated images are not supported. |
| .value[0].i32 | Whether the image is repeated. The parameter type is [ArkUI_ImageRepeat](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-h#arkui_imagerepeat). |
| .object | **PixelMap** object. The parameter type is [ArkUI_DrawableDescriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-drawabledescriptor). |

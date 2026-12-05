---
title: "OH_Pixelmap_InitializationOptions"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule-oh-pixelmap-initializationoptions
fileName: capi-image-nativemodule-oh-pixelmap-initializationoptions
lang: en
section: "Guides and API references > API references > Media > Image Kit > C APIs > Structs"
updated: "2026-12-02 11:54:27"
---
# OH_Pixelmap_InitializationOptions

```
struct OH_Pixelmap_InitializationOptions
```

#### Overview

OH_Pixelmap_InitializationOptions is an initialization options struct encapsulated at the native layer. It specifies properties such as image width, height, pixel format, and alpha type for PixelMap creation. It is suitable for scenarios where a PixelMap needs to be created at the native layer with customized initialization properties.

Use the [OH_PixelmapInitializationOptions_Create](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-pixelmap-native-h#oh_pixelmapinitializationoptions_create) function to create an OH_Pixelmap_InitializationOptions object. After use, call the [OH_PixelmapInitializationOptions_Release](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-pixelmap-native-h#oh_pixelmapinitializationoptions_release) function to release resources. The two functions must be used in pairs; otherwise, memory leaks may occur.

The table below describes the content and operation mode of the OH_Pixelmap_InitializationOptions struct.

| Field Type | Field Name | Field Description | Operation Function | Function Description |
| --- | --- | --- | --- | --- |
| uint32_t | width | Image width, in pixels. The value must be greater than 0, and the maximum value is limited by the system memory. | [OH_PixelmapInitializationOptions_GetWidth](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-pixelmap-native-h#oh_pixelmapinitializationoptions_getwidth) | Obtains the image width. |
| uint32_t | width | Image width, in pixels. The value must be greater than 0, and the maximum value is limited by the system memory. | [OH_PixelmapInitializationOptions_SetWidth](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-pixelmap-native-h#oh_pixelmapinitializationoptions_setwidth) | Sets the image width. |
| uint32_t | height | Image height, in pixels. The value must be greater than 0, and the maximum value is limited by the system memory. | [OH_PixelmapInitializationOptions_GetHeight](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-pixelmap-native-h#oh_pixelmapinitializationoptions_getheight) | Obtains the image height. |
| uint32_t | height | Image height, in pixels. The value must be greater than 0, and the maximum value is limited by the system memory. | [OH_PixelmapInitializationOptions_SetHeight](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-pixelmap-native-h#oh_pixelmapinitializationoptions_setheight) | Sets the image height. |
| int32_t | pixelFormat | Pixel format. For valid values, see [PIXEL_FORMAT](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-pixelmap-native-h#pixel_format). Select an appropriate pixel format based on whether the image requires a alpha channel and the memory usage requirements. For the applicable scenarios of each enum value, see the PIXEL_FORMAT Enumeration Description. | [OH_PixelmapInitializationOptions_GetPixelFormat](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-pixelmap-native-h#oh_pixelmapinitializationoptions_getpixelformat) | Obtains the pixel format. |
| int32_t | pixelFormat | Pixel format. For valid values, see [PIXEL_FORMAT](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-pixelmap-native-h#pixel_format). Select an appropriate pixel format based on whether the image requires a alpha channel and the memory usage requirements. For the applicable scenarios of each enum value, see the PIXEL_FORMAT Enumeration Description. | [OH_PixelmapInitializationOptions_SetPixelFormat](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-pixelmap-native-h#oh_pixelmapinitializationoptions_setpixelformat) | Sets the pixel format. |
| int32_t | alphaType | Alpha type. For valid values, see [PIXELMAP_ALPHA_TYPE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-pixelmap-native-h#pixelmap_alpha_type). Select an appropriate type based on whether the image requires premultiplied alpha processing. For the applicable scenarios of each enum value, see the PIXELMAP_ALPHA_TYPE Enumeration Description. | [OH_PixelmapInitializationOptions_GetAlphaType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-pixelmap-native-h#oh_pixelmapinitializationoptions_getalphatype) | Obtains the alpha type. |
| int32_t | alphaType | Alpha type. For valid values, see [PIXELMAP_ALPHA_TYPE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-pixelmap-native-h#pixelmap_alpha_type). Select an appropriate type based on whether the image requires premultiplied alpha processing. For the applicable scenarios of each enum value, see the PIXELMAP_ALPHA_TYPE Enumeration Description. | [OH_PixelmapInitializationOptions_SetAlphaType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-pixelmap-native-h#oh_pixelmapinitializationoptions_setalphatype) | Sets the alpha type. |

**Since**: 12

**Related module**: [Image_NativeModule](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule)

**Header file**: [pixelmap_native.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-pixelmap-native-h)

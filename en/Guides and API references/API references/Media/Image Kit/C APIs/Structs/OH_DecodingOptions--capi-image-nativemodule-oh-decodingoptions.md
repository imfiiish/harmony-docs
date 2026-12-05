---
title: "OH_DecodingOptions"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule-oh-decodingoptions
fileName: capi-image-nativemodule-oh-decodingoptions
lang: en
section: "Guides and API references > API references > Media > Image Kit > C APIs > Structs"
updated: "2026-12-02 11:54:04"
---
# OH_DecodingOptions

```
typedef struct OH_DecodingOptions OH_DecodingOptions
```

#### Overview

The OH_DecodingOptions struct describes the decoding options encapsulated at the native layer. The struct is used to set decoding options and is passed in as an input parameter for creating a PixelMap. For details, see [OH_ImageSourceNative_CreatePixelmap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-source-native-h#oh_imagesourcenative_createpixelmap).

The struct cannot be directly operated. Instead, functions must be called to create and release the struct and operate the fields in the struct.

To create an OH_DecodingOptions object, call [OH_DecodingOptions_Create](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-source-native-h#oh_decodingoptions_create).

To release an OH_DecodingOptions object, call [OH_DecodingOptions_Release](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-source-native-h#oh_decodingoptions_release).

Usage restrictions: OH_DecodingOptions is used to configure PixelMap decoding parameters. It is typically used as an input parameter for [OH_ImageSourceNative_CreatePixelmap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-source-native-h#oh_imagesourcenative_createpixelmap), [OH_ImageSourceNative_CreatePixelmapUsingAllocator](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-source-native-h#oh_imagesourcenative_createpixelmapusingallocator), or [OH_ImageSourceNative_CreatePixelmapList](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-source-native-h#oh_imagesourcenative_createpixelmaplist). Before use, an object must be created via [OH_DecodingOptions_Create](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-source-native-h#oh_decodingoptions_create). After use, call [OH_DecodingOptions_Release](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-source-native-h#oh_decodingoptions_release) to release the object.

Resource management: Releasing an OH_ImageSourceNative object or a decoded OH_PixelmapNative object does not automatically release the OH_DecodingOptions object. After an OH_DecodingOptions object is released, it should not be passed to decoding APIs or have its field getter and setter functions called.

The table below describes the content and operation mode of the OH_DecodingOptions struct.

| Field Type | Field Name | Field Description | Default Value | Getter Function | Setter Function |
| --- | --- | --- | --- | --- | --- |
| int32_t | pixelFormat | Pixel format. | RGBA_8888 | [OH_DecodingOptions_GetPixelFormat](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-source-native-h#oh_decodingoptions_getpixelformat) | [OH_DecodingOptions_SetPixelFormat](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-source-native-h#oh_decodingoptions_setpixelformat) |
| uint32_t | index | Index of the image to decode. | 0 | [OH_DecodingOptions_GetIndex](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-source-native-h#oh_decodingoptions_getindex) | [OH_DecodingOptions_SetIndex](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-source-native-h#oh_decodingoptions_setindex) |
| float | rotate | Angle to rotate. | The unit is degree (deg), and the default value is **0**. | [OH_DecodingOptions_GetRotate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-source-native-h#oh_decodingoptions_getrotate) | [OH_DecodingOptions_SetRotate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-source-native-h#oh_decodingoptions_setrotate) |
| Image_Size | desiredSize | Desired output size. | Defaults to the original image size. | [OH_DecodingOptions_GetDesiredSize](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-source-native-h#oh_decodingoptions_getdesiredsize) | [OH_DecodingOptions_SetDesiredSize](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-source-native-h#oh_decodingoptions_setdesiredsize) |
| Image_Region | desiredRegion | Region to decode. | Defaults to the region of the full image size. | [OH_DecodingOptions_GetDesiredRegion](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-source-native-h#oh_decodingoptions_getdesiredregion) | [OH_DecodingOptions_SetDesiredRegion](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-source-native-h#oh_decodingoptions_setdesiredregion) |
| int32_t | desiredDynamicRange | Desired dynamic range. | SDR | [OH_DecodingOptions_GetDesiredDynamicRange](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-source-native-h#oh_decodingoptions_getdesireddynamicrange) | [OH_DecodingOptions_SetDesiredDynamicRange](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-source-native-h#oh_decodingoptions_setdesireddynamicrange) |
| int32_t | desiredColorSpace | Desired color space. | Default color space. | [OH_DecodingOptions_GetDesiredColorSpace](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-source-native-h#oh_decodingoptions_getdesiredcolorspace) | [OH_DecodingOptions_SetDesiredColorSpace](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-source-native-h#oh_decodingoptions_setdesiredcolorspace) |
| Image_Region | cropRegion | Cropping region. | Defaults to the region of the full image size. | [OH_DecodingOptions_GetCropRegion](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-source-native-h#oh_decodingoptions_getcropregion) | [OH_DecodingOptions_SetCropRegion](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-source-native-h#oh_decodingoptions_setcropregion) |
| int32_t | cropAndScaleStrategy | Crop and scale strategy. | 0 | [OH_DecodingOptions_GetCropAndScaleStrategy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-source-native-h#oh_decodingoptions_getcropandscalestrategy) | [OH_DecodingOptions_SetCropAndScaleStrategy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-source-native-h#oh_decodingoptions_setcropandscalestrategy) |

**Since**: 12

**Related module**: [Image_NativeModule](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule)

**Header file**: [image_source_native.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-source-native-h)

**Related development guide:** [Image Decoding Using Image_NativeModule](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/image-source-c), [Image Region Decoding and Downsampling (C/C++)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/image-region-and-downsampling-c), [HDR Image Decoding Using Image_NativeModule](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/image-hdr-decoding-c)

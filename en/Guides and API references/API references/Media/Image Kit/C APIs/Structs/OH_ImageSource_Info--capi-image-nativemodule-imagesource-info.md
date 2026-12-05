---
title: "OH_ImageSource_Info"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule-imagesource-info
fileName: capi-image-nativemodule-imagesource-info
lang: en
section: "Guides and API references > API references > Media > Image Kit > C APIs > Structs"
updated: "2026-12-02 11:54:01"
---
# OH_ImageSource_Info

```
struct OH_ImageSource_Info
```

#### Overview

The OH_ImageSource_Info struct describes the image source information encapsulated at the native layer. The struct cannot be directly operated. Instead, functions must be called to create and release the struct and operate the fields in the struct.

Call [OH_ImageSourceInfo_Create](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-source-native-h#oh_imagesourceinfo_create) to create an OH_ImageSource_Info object.

Call [OH_ImageSourceNative_GetImageInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-source-native-h#oh_imagesourcenative_getimageinfo) to write the image information from OH_ImageSourceNative into the created OH_ImageSource_Info object.

Call [OH_ImageSourceInfo_Release](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-source-native-h#oh_imagesourceinfo_release) to release the OH_ImageSource_Info object.

Usage restrictions: The OH_ImageSource_Info object is typically used with [OH_ImageSourceNative_GetImageInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-source-native-h#oh_imagesourcenative_getimageinfo) to carry information such as the width, height, dynamic range, and MIME type of a specified image. Before use, create the object through [OH_ImageSourceInfo_Create](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-source-native-h#oh_imagesourceinfo_create). After use, call [OH_ImageSourceInfo_Release](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-source-native-h#oh_imagesourceinfo_release) to release the object.

The table below describes the content and operation mode of the OH_ImageSource_Info struct.

| Field Type | Field Name | Field Description | Operation Function | Function Description |
| --- | --- | --- | --- | --- |
| uint32_t | width | Image width. | [OH_ImageSourceInfo_GetWidth](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-source-native-h#oh_imagesourceinfo_getwidth) | Obtains the image width. |
| uint32_t | height | Image height. | [OH_ImageSourceInfo_GetHeight](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-source-native-h#oh_imagesourceinfo_getheight) | Obtains the image height. |
| bool | isHdr | Whether the image is High Dynamic Range (HDR). | [OH_ImageSourceInfo_GetDynamicRange](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-source-native-h#oh_imagesourceinfo_getdynamicrange) | Obtains whether the image is HDR. |
| [Image_MimeType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule-image-string) | mimeType | MIME type of the image source. | [OH_ImageSourceInfo_GetMimeType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-source-native-h#oh_imagesourceinfo_getmimetype) | Obtains the MIME type of the image. |

**mimeType.data** obtained through [OH_ImageSourceInfo_GetMimeType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-source-native-h#oh_imagesourceinfo_getmimetype) points to the memory held internally by the OH_ImageSource_Info object. After [OH_ImageSourceInfo_Release](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-source-native-h#oh_imagesourceinfo_release) is called to release OH_ImageSource_Info, this address becomes invalid. If you need to continue using the MIME type data after the release, perform a deep copy before the release.

**Since**: 12

**Related module**: [Image_NativeModule](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule)

**Header file**: [image_source_native.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-source-native-h)

**Related development guide:** [Using Image_NativeModule for Image Decoding](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/image-source-c), [Image Region Decoding and Downsampling (C/C++)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/image-region-and-downsampling-c), [Using Image_NativeModule for Animated Image Decoding](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/image-animated-decoding-c), [Using Image_NativeModule for HDR Image Decoding](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/image-hdr-decoding-c)

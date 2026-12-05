---
title: "OH_Pixelmap_ImageInfo"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule-oh-pixelmap-imageinfo
fileName: capi-image-nativemodule-oh-pixelmap-imageinfo
lang: en
section: "Guides and API references > API references > Media > Image Kit > C APIs > Structs"
updated: "2026-12-02 11:54:29"
---
# OH_Pixelmap_ImageInfo

```
struct OH_Pixelmap_ImageInfo
```

#### Overview

The OH_Pixelmap_ImageInfo struct encapsulates image pixel information at the native layer. It stores the width, height, row stride, pixel format, alpha type, and whether it is an HDR image, and is used to query Pixelmap properties at the native layer.

To create an OH_Pixelmap_ImageInfo object, call [OH_PixelmapImageInfo_Create](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-pixelmap-native-h#oh_pixelmapimageinfo_create). After use, call [OH_PixelmapImageInfo_Release](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-pixelmap-native-h#oh_pixelmapimageinfo_release) to release the resources. The two functions must be used in pairs; otherwise, memory leaks may occur.

The table below describes the content and operation mode of the OH_Pixelmap_ImageInfo struct.

| Field Type | Field Name | Field Description | Operation Function | Function Description |
| --- | --- | --- | --- | --- |
| uint32_t | width | Image width, in px. | [OH_PixelmapImageInfo_GetWidth](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-pixelmap-native-h#oh_pixelmapimageinfo_getwidth) | Obtains the image width. |
| uint32_t | height | Image height, in px. | [OH_PixelmapImageInfo_GetHeight](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-pixelmap-native-h#oh_pixelmapimageinfo_getheight) | Obtains the image height. |
| uint32_t | rowStride | Row stride, which indicates the space occupied by each row of pixels in memory, in bytes. Affected by memory alignment, this value may be greater than the actual number of bytes of pixel data corresponding to the image width. | [OH_PixelmapImageInfo_GetRowStride](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-pixelmap-native-h#oh_pixelmapimageinfo_getrowstride) | Obtains the row stride. |
| int32_t | pixelFormat | Pixel format, which indicates the color channel arrangement and bit depth information of the pixel data. For the value range, see [PIXEL_FORMAT](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-pixelmap-native-h#pixel_format). | [OH_PixelmapImageInfo_GetPixelFormat](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-pixelmap-native-h#oh_pixelmapimageinfo_getpixelformat) | Obtains the pixel format. |
| int32_t | alphaType | Alpha type. For details about the value, see [PIXELMAP_ALPHA_TYPE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-pixelmap-native-h#pixelmap_alpha_type). | [OH_PixelmapImageInfo_GetAlphaType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-pixelmap-native-h#oh_pixelmapimageinfo_getalphatype) | Obtains the alpha type. |
| bool | isHdr | Whether the PixelMap is high dynamic range (HDR). The value **true** indicates HDR, and **false** indicates non-HDR. | [OH_PixelmapImageInfo_GetDynamicRange](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-pixelmap-native-h#oh_pixelmapimageinfo_getdynamicrange) | Checks whether the PixelMap is HDR. The value **true** indicates HDR, and **false** indicates non-HDR. |

**Since**: 12

**Related module**: [Image_NativeModule](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule)

**Header file**: [pixelmap_native.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-pixelmap-native-h)

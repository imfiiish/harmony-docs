---
title: "OH_AuxiliaryPictureInfo"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule-oh-auxiliarypictureinfo
fileName: capi-image-nativemodule-oh-auxiliarypictureinfo
lang: en
section: "Guides and API references > API references > Media > Image Kit > C APIs > Structs"
updated: "2026-12-02 11:54:41"
---
# OH_AuxiliaryPictureInfo

```
struct OH_AuxiliaryPictureInfo
typedef struct OH_AuxiliaryPictureInfo OH_AuxiliaryPictureInfo
```

#### Overview

The struct describes the auxiliary picture information, which is used to perform operations related to the auxiliary picture information.

Use the [OH_AuxiliaryPictureInfo_Create](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-picture-native-h#oh_auxiliarypictureinfo_create) function to create an OH_AuxiliaryPictureInfo object.

Use the [OH_AuxiliaryPictureNative_GetInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-picture-native-h#oh_auxiliarypicturenative_getinfo) function to obtain an OH_AuxiliaryPictureInfo object from an OH_AuxiliaryPictureNative object.

Use the [OH_AuxiliaryPictureInfo_Release](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-picture-native-h#oh_auxiliarypictureinfo_release) function to release an OH_AuxiliaryPictureInfo object.

Usage restrictions: Before using an OH_AuxiliaryPictureInfo object, you must first create or obtain the object. After use, call [OH_AuxiliaryPictureInfo_Release](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-picture-native-h#oh_auxiliarypictureinfo_release) to release the object. When calling [OH_AuxiliaryPictureInfo_GetType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-picture-native-h#oh_auxiliarypictureinfo_gettype), [OH_AuxiliaryPictureInfo_GetSize](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-picture-native-h#oh_auxiliarypictureinfo_getsize), [OH_AuxiliaryPictureInfo_GetRowStride](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-picture-native-h#oh_auxiliarypictureinfo_getrowstride), or [OH_AuxiliaryPictureInfo_GetPixelFormat](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-picture-native-h#oh_auxiliarypictureinfo_getpixelformat), nullptr must not be passed to the output parameters. If the API call fails, the content of the output parameters must not be used in subsequent processes. Manually set OH_AuxiliaryPictureInfo only when the actual state of the auxiliary picture is inconsistent with the OH_AuxiliaryPictureInfo object information, or when there is a clear business requirement to do so.

Resource management: The OH_AuxiliaryPictureInfo object returned successfully by [OH_AuxiliaryPictureNative_GetInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-picture-native-h#oh_auxiliarypicturenative_getinfo) is managed by the caller. When setting auxiliary picture information through [OH_AuxiliaryPictureNative_SetInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-picture-native-h#oh_auxiliarypicturenative_setinfo), the API reads and saves the information values from OH_AuxiliaryPictureInfo. After the API returns, the caller is still responsible for managing the lifecycle of the OH_AuxiliaryPictureInfo object.

The content and operation methods of the OH_AuxiliaryPictureInfo struct are as follows.

| Type | Name | Description | Getter Function | Setter Function |
| --- | --- | --- | --- | --- |
| [Image_AuxiliaryPictureType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-picture-native-h#image_auxiliarypicturetype) | type | Auxiliary picture type. | [OH_AuxiliaryPictureInfo_GetType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-picture-native-h#oh_auxiliarypictureinfo_gettype) | [OH_AuxiliaryPictureInfo_SetType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-picture-native-h#oh_auxiliarypictureinfo_settype) |
| [Image_Size](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule-image-size) | size | Auxiliary picture size. | [OH_AuxiliaryPictureInfo_GetSize](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-picture-native-h#oh_auxiliarypictureinfo_getsize) | [OH_AuxiliaryPictureInfo_SetSize](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-picture-native-h#oh_auxiliarypictureinfo_setsize) |
| uint32_t | rowStride | Row stride, which is the space occupied by each row of pixels in memory. | [OH_AuxiliaryPictureInfo_GetRowStride](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-picture-native-h#oh_auxiliarypictureinfo_getrowstride) | [OH_AuxiliaryPictureInfo_SetRowStride](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-picture-native-h#oh_auxiliarypictureinfo_setrowstride) |
| [PIXEL_FORMAT](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-pixelmap-native-h#pixel_format) | pixelFormat | Pixel format. | [OH_AuxiliaryPictureInfo_GetPixelFormat](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-picture-native-h#oh_auxiliarypictureinfo_getpixelformat) | [OH_AuxiliaryPictureInfo_SetPixelFormat](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-picture-native-h#oh_auxiliarypictureinfo_setpixelformat) |

**Since**: 13

**Related module**: [Image_NativeModule](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule)

**Header file**: [picture_native.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-picture-native-h)

**Related development guide:** [Decoding Multi-Image Objects Using Image_NativeModule](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/image-source-picture-c)

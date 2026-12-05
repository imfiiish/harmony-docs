---
title: "OH_AuxiliaryPictureNative"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule-oh-auxiliarypicturenative
fileName: capi-image-nativemodule-oh-auxiliarypicturenative
lang: en
section: "Guides and API references > API references > Media > Image Kit > C APIs > Structs"
updated: "2026-12-02 11:54:41"
---
# OH_AuxiliaryPictureNative

```
struct OH_AuxiliaryPictureNative
typedef struct OH_AuxiliaryPictureNative OH_AuxiliaryPictureNative
```

#### Overview

The struct describes the auxiliary picture, which is used to perform operations related to the auxiliary picture.

Creates an OH_AuxiliaryPictureNative object using the [OH_AuxiliaryPictureNative_Create](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-picture-native-h#oh_auxiliarypicturenative_create) function.

Obtains an OH_AuxiliaryPictureNative object from an OH_PictureNative object by auxiliary picture type using the [OH_PictureNative_GetAuxiliaryPicture](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-picture-native-h#oh_picturenative_getauxiliarypicture) function.

Releases an OH_AuxiliaryPictureNative object using the [OH_AuxiliaryPictureNative_Release](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-picture-native-h#oh_auxiliarypicturenative_release) function.

Usage restrictions: Before using an OH_AuxiliaryPictureNative object, you must first create or obtain the object. After use, call [OH_AuxiliaryPictureNative_Release](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-picture-native-h#oh_auxiliarypicturenative_release) to release the object. When creating an object using [OH_AuxiliaryPictureNative_Create](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-picture-native-h#oh_auxiliarypicturenative_create), **data**, **size**, and **auxiliaryPicture** must not be null pointers, **dataLength** must be greater than 0, and **type** must be a currently supported [Image_AuxiliaryPictureType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-picture-native-h#image_auxiliarypicturetype).

Resource management: Releasing an OH_PictureNative object does not automatically release the OH_AuxiliaryPictureNative object obtained from it. Releasing an OH_AuxiliaryPictureNative object does not remove the corresponding auxiliary picture from the OH_PictureNative object. The OH_AuxiliaryPictureInfo object obtained through [OH_AuxiliaryPictureNative_GetInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-picture-native-h#oh_auxiliarypicturenative_getinfo) is managed by the caller and must be released by calling [OH_AuxiliaryPictureInfo_Release](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-picture-native-h#oh_auxiliarypictureinfo_release) after use. The OH_PictureMetadata object obtained through [OH_AuxiliaryPictureNative_GetMetadata](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-picture-native-h#oh_auxiliarypicturenative_getmetadata) is managed by the caller and must be released by calling [OH_PictureMetadata_Release](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-common-h#oh_picturemetadata_release) after use. If an API call fails, the content of the output parameters must not be used in subsequent processes.

The following describes the content and operations of the OH_AuxiliaryPictureNative struct.

| Field Type | Field Name | Field Description | Operation Function | Function Description |
| --- | --- | --- | --- | --- |
| uint8_t | pixels | Auxiliary picture pixel data. | [OH_AuxiliaryPictureNative_ReadPixels](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-picture-native-h#oh_auxiliarypicturenative_readpixels) | Reads the pixel data of the auxiliary picture. |
| uint8_t | pixels | Auxiliary picture pixel data. | [OH_AuxiliaryPictureNative_WritePixels](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-picture-native-h#oh_auxiliarypicturenative_writepixels) | Writes pixel data to the auxiliary picture. |
| [Image_AuxiliaryPictureType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-picture-native-h#image_auxiliarypicturetype) | type | Auxiliary picture type. | [OH_AuxiliaryPictureNative_GetType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-picture-native-h#oh_auxiliarypicturenative_gettype) | Obtains the auxiliary picture type. |
| [OH_AuxiliaryPictureInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule-oh-auxiliarypictureinfo) | info | Auxiliary picture information. | [OH_AuxiliaryPictureNative_GetInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-picture-native-h#oh_auxiliarypicturenative_getinfo) | Obtains the auxiliary picture information. |
| [OH_AuxiliaryPictureInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule-oh-auxiliarypictureinfo) | info | Auxiliary picture information. | [OH_AuxiliaryPictureNative_SetInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-picture-native-h#oh_auxiliarypicturenative_setinfo) | Sets the auxiliary picture information. |
| [OH_PictureMetadata](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule-oh-picturemetadata) | metadata | Auxiliary picture metadata. | [OH_AuxiliaryPictureNative_GetMetadata](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-picture-native-h#oh_auxiliarypicturenative_getmetadata) | Obtains the metadata of the auxiliary picture. |
| [OH_PictureMetadata](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule-oh-picturemetadata) | metadata | Auxiliary picture metadata. | [OH_AuxiliaryPictureNative_SetMetadata](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-picture-native-h#oh_auxiliarypicturenative_setmetadata) | Sets the metadata of the auxiliary picture. |

**Since**: 13

**Related module**: [Image_NativeModule](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule)

**Header file**: [picture_native.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-picture-native-h)

**Related development guide:** [Decoding Multi-Image Objects Using Image_NativeModule](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/image-source-picture-c)

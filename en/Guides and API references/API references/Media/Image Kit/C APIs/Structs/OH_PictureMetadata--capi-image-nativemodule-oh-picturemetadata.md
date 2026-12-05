---
title: "OH_PictureMetadata"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule-oh-picturemetadata
fileName: capi-image-nativemodule-oh-picturemetadata
lang: en
section: "Guides and API references > API references > Media > Image Kit > C APIs > Structs"
updated: "2026-12-02 11:54:32"
---
# OH_PictureMetadata

```
typedef struct OH_PictureMetadata OH_PictureMetadata
```

#### Overview

OH_PictureMetadata is used to carry picture metadata.

There are multiple ways to create and obtain OH_PictureMetadata.

| Function | Description |
| --- | --- |
| [OH_PictureMetadata_Create()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-common-h#oh_picturemetadata_create) | Creates an OH_PictureMetadata pointer. |
| [OH_PictureMetadata_Clone()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-common-h#oh_picturemetadata_clone) | Copies the metadata. |
| [OH_PictureNative_GetMetadata()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-picture-native-h#oh_picturenative_getmetadata) | Obtains the metadata of the main image. |
| [OH_AuxiliaryPictureNative_GetMetadata()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-picture-native-h#oh_auxiliarypicturenative_getmetadata) | Obtains the metadata of the auxiliary picture. |

Use the [OH_PictureMetadata_Release()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-common-h#oh_picturemetadata_release) function to release the OH_PictureMetadata object.

Resource management: The OH_PictureMetadata object obtained through [OH_PictureMetadata_Create()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-common-h#oh_picturemetadata_create), [OH_PictureMetadata_Clone()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-common-h#oh_picturemetadata_clone), [OH_PictureNative_GetMetadata()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-picture-native-h#oh_picturenative_getmetadata), or [OH_AuxiliaryPictureNative_GetMetadata()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-picture-native-h#oh_auxiliarypicturenative_getmetadata) is managed by the caller. After use, call [OH_PictureMetadata_Release()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-common-h#oh_picturemetadata_release) to release it. When setting metadata through [OH_PictureNative_SetMetadata()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-picture-native-h#oh_picturenative_setmetadata) or [OH_AuxiliaryPictureNative_SetMetadata()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-picture-native-h#oh_auxiliarypicturenative_setmetadata), the API does not release the passed-in OH_PictureMetadata object.

The content and operation methods of the OH_PictureMetadata struct are as follows.

| Field Type | Field Name | Field Description | Field Getter Function | Field Setter Function |
| --- | --- | --- | --- | --- |
| [Image_String](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule-image-string) | property | Metadata property. | [OH_PictureMetadata_GetProperty()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-common-h#oh_picturemetadata_getproperty), [OH_PictureMetadata_GetPropertyWithNull()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-common-h#oh_picturemetadata_getpropertywithnull) | [OH_PictureMetadata_SetProperty()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-common-h#oh_picturemetadata_setproperty) |
| OH_PictureMetadata | metadata | Copy of the metadata object. | [OH_PictureMetadata_Clone()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-common-h#oh_picturemetadata_clone) | - |

**Since**: 13

**Related module**: [Image_NativeModule](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule)

**Header file**: [image_common.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-common-h)

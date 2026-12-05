---
title: "picture_native.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-picture-native-h
fileName: capi-picture-native-h
lang: en
section: "Guides and API references > API references > Media > Image Kit > C APIs > Header Files"
updated: "2026-12-02 11:54:13"
---
# picture_native.h

#### Overview

The file declares the APIs for obtaining picture data and information.

**File to include**: <multimedia/image_framework/image/picture_native.h>

**Library**: libpicture.so

**System capability**: SystemCapability.Multimedia.Image.Core

**Since**: 13

**Related module**: [Image_NativeModule](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule)

#### Summary

#### Structs

| Name | typedef Keyword | Description |
| --- | --- | --- |
| [OH_PictureNative_AuxiliaryPictureCopyItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule-oh-picturenative-auxiliarypicturecopyitem) | OH_PictureNative_AuxiliaryPictureCopyItem | Specifies the copy rules for auxiliary pictures when creating a deep copy of a PictureNative object. It describes how to copy an auxiliary picture from one type to another. |
| [OH_PictureNative_MetadataCopyItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule-oh-picturenative-metadatacopyitem) | OH_PictureNative_MetadataCopyItem | Specifies the copy rules for metadata when creating a deep copy of a PictureNative object. It describes how to copy metadata from one type to another. |
| [OH_PictureNative](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule-oh-picturenative) | OH_PictureNative | Describes the picture, which is used to perform operations related to the picture. Picture is an object that includes a main picture, auxiliary picture, and metadata. The main picture contains most information about the image and is mainly used to render the image. The auxiliary picture is used to store data related to but different from the main picture, revealing more comprehensive details. The metadata is generally used to store information about the image file. |
| [OH_AuxiliaryPictureNative](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule-oh-auxiliarypicturenative) | OH_AuxiliaryPictureNative | Describes the auxiliary picture, which is used to perform operations related to the auxiliary picture. |
| [OH_AuxiliaryPictureInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule-oh-auxiliarypictureinfo) | OH_AuxiliaryPictureInfo | Describes the auxiliary picture information, which is used to perform operations related to the auxiliary picture information. |
| [OH_ComposeOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule-oh-composeoptions) | OH_ComposeOptions | HDR composition option struct encapsulated at the native layer. It is used to specify parameters used for HDR composition, such as the target pixel format. |

#### Enums

| Name | typedef Keyword | Description |
| --- | --- | --- |
| [Image_AuxiliaryPictureType](#image_auxiliarypicturetype) | Image_AuxiliaryPictureType | Type of the auxiliary picture. |

#### Functions

| Name | Description |
| --- | --- |
| [Image_ErrorCode OH_ComposeOptions_Create(OH_ComposeOptions **options)](#oh_composeoptions_create) | Creates an **OH_ComposeOptions** instance. |
| [Image_ErrorCode OH_ComposeOptions_SetDesiredPixelFormat(OH_ComposeOptions *options, PIXEL_FORMAT desiredPixelFormat)](#oh_composeoptions_setdesiredpixelformat) | Sets the pixel format in **OH_ComposeOptions**. |
| [Image_ErrorCode OH_ComposeOptions_GetDesiredPixelFormat(OH_ComposeOptions *options, PIXEL_FORMAT *desiredPixelFormat)](#oh_composeoptions_getdesiredpixelformat) | Obtains the pixel format in **OH_ComposeOptions**. |
| [Image_ErrorCode OH_ComposeOptions_Release(OH_ComposeOptions *options)](#oh_composeoptions_release) | Releases the pointer to **OH_ComposeOptions**. |
| [Image_ErrorCode OH_PictureNative_CreatePicture(OH_PixelmapNative *mainPixelmap, OH_PictureNative **picture)](#oh_picturenative_createpicture) | Creates the pointer to an OH_PictureNative object. |
| [Image_ErrorCode OH_PictureNative_GetMainPixelmap(OH_PictureNative *picture, OH_PixelmapNative **mainPixelmap)](#oh_picturenative_getmainpixelmap) | Obtains the pointer to the OH_PixelmapNative object of a main picture. |
| [Image_ErrorCode OH_PictureNative_GetHdrComposedPixelmap(OH_PictureNative *picture, OH_PixelmapNative **hdrPixelmap)](#oh_picturenative_gethdrcomposedpixelmap) | Obtains the pointer to the OH_PixelmapNative object of an HDR picture. |
| [Image_ErrorCode OH_PictureNative_GetHdrComposedPixelmapWithOptions(OH_PictureNative *picture, OH_ComposeOptions *options, OH_PixelmapNative **hdrPixelmap)](#oh_picturenative_gethdrcomposedpixelmapwithoptions) | Obtains the pointer to **OH_PixelmapNative** of an HDR picture based on **OH_ComposeOptions**. |
| [Image_ErrorCode OH_PictureNative_GetGainmapPixelmap(OH_PictureNative *picture, OH_PixelmapNative **gainmapPixelmap)](#oh_picturenative_getgainmappixelmap) | Obtains the pointer to the OH_PixelmapNative object of a gain map. |
| [Image_ErrorCode OH_PictureNative_SetAuxiliaryPicture(OH_PictureNative *picture, Image_AuxiliaryPictureType type, OH_AuxiliaryPictureNative *auxiliaryPicture)](#oh_picturenative_setauxiliarypicture) | Sets an auxiliary picture. |
| [Image_ErrorCode OH_PictureNative_GetAuxiliaryPicture(OH_PictureNative *picture, Image_AuxiliaryPictureType type, OH_AuxiliaryPictureNative **auxiliaryPicture)](#oh_picturenative_getauxiliarypicture) | Obtains an auxiliary picture by type. |
| [Image_ErrorCode OH_PictureNative_GetMetadata(OH_PictureNative *picture, Image_MetadataType metadataType, OH_PictureMetadata **metadata)](#oh_picturenative_getmetadata) | Obtains the metadata of a main picture. |
| [Image_ErrorCode OH_PictureNative_SetMetadata(OH_PictureNative *picture, Image_MetadataType metadataType, OH_PictureMetadata *metadata)](#oh_picturenative_setmetadata) | Sets the metadata for a main picture. |
| [Image_ErrorCode OH_PictureNative_GetAuxiliaryPictureCount(OH_PictureNative *picture, uint32_t *count)](#oh_picturenative_getauxiliarypicturecount) | Obtains the number of auxiliary pictures. |
| [Image_ErrorCode OH_PictureNative_GetAuxiliaryPictureTypes(OH_PictureNative *picture, Image_AuxiliaryPictureType *auxiliaryPictureTypes, uint32_t *count)](#oh_picturenative_getauxiliarypicturetypes) | Obtains the type of an auxiliary picture. |
| [Image_ErrorCode OH_PictureNative_GetMetadataCount(OH_PictureNative *picture, uint32_t *count)](#oh_picturenative_getmetadatacount) | Obtains the number of metadata items in a Picture object. |
| [Image_ErrorCode OH_PictureNative_GetMetadataTypes(OH_PictureNative *picture, Image_MetadataType *metadataTypes, uint32_t *count)](#oh_picturenative_getmetadatatypes) | Obtains the metadata type in a Picture object. |
| [Image_ErrorCode OH_PictureNative_RemoveAuxiliaryPicture(OH_PictureNative *picture, Image_AuxiliaryPictureType type)](#oh_picturenative_removeauxiliarypicture) | Removes an auxiliary image from a Picture object. |
| [Image_ErrorCode OH_PictureNative_RemoveMetadata(OH_PictureNative *picture, Image_MetadataType type)](#oh_picturenative_removemetadata) | Removes metadata from a Picture object. |
| [Image_ErrorCode OH_PictureNative_DeepCopyWithItems(OH_PictureNative *source, const OH_PictureNative_AuxiliaryPictureCopyItem *auxiliaryPictureCopyItems, uint32_t auxiliaryPictureCopyCount, const OH_PictureNative_MetadataCopyItem *metadataCopyItems, uint32_t metadataCopyCount, Image_AuxiliaryPictureType *sourceAuxPictureAsMainPixelMap, OH_PictureNative **picture)](#oh_picturenative_deepcopywithitems) | Creates a deep copy of a PictureNative object and copies the specified auxiliary picture and metadata to the specified target type. |
| [Image_ErrorCode OH_PictureNative_Release(OH_PictureNative *picture)](#oh_picturenative_release) | Releases the pointer to an OH_PictureNative object. |
| [Image_ErrorCode OH_AuxiliaryPictureNative_Create(uint8_t *data, size_t dataLength, Image_Size *size, Image_AuxiliaryPictureType type, OH_AuxiliaryPictureNative **auxiliaryPicture)](#oh_auxiliarypicturenative_create) | Creates the pointer to an OH_AuxiliaryPictureNative object. This API supports only continuous pixel data whose [PIXEL_FORMAT](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-pixelmap-native-h#pixel_format) is BGRA_8888 and creates an auxiliary picture in RGBA_8888 format. |
| [Image_ErrorCode OH_AuxiliaryPictureNative_WritePixels(OH_AuxiliaryPictureNative *auxiliaryPicture, uint8_t *source, size_t bufferSize)](#oh_auxiliarypicturenative_writepixels) | Reads pixels in the buffer and writes the result to an auxiliary picture. |
| [Image_ErrorCode OH_AuxiliaryPictureNative_ReadPixels(OH_AuxiliaryPictureNative *auxiliaryPicture, uint8_t *destination, size_t *bufferSize)](#oh_auxiliarypicturenative_readpixels) | Reads pixels of an auxiliary picture and writes the result to the buffer. |
| [Image_ErrorCode OH_AuxiliaryPictureNative_GetType(OH_AuxiliaryPictureNative *auxiliaryPicture, Image_AuxiliaryPictureType *type)](#oh_auxiliarypicturenative_gettype) | Obtains the type of an auxiliary picture. |
| [Image_ErrorCode OH_AuxiliaryPictureNative_GetInfo(OH_AuxiliaryPictureNative *auxiliaryPicture, OH_AuxiliaryPictureInfo **info)](#oh_auxiliarypicturenative_getinfo) | Obtains the information of an auxiliary picture. |
| [Image_ErrorCode OH_AuxiliaryPictureNative_SetInfo(OH_AuxiliaryPictureNative *auxiliaryPicture, OH_AuxiliaryPictureInfo *info)](#oh_auxiliarypicturenative_setinfo) | Sets the information for an auxiliary picture. |
| [Image_ErrorCode OH_AuxiliaryPictureNative_GetMetadata(OH_AuxiliaryPictureNative *auxiliaryPicture, Image_MetadataType metadataType, OH_PictureMetadata **metadata)](#oh_auxiliarypicturenative_getmetadata) | Obtains the metadata of an auxiliary picture. |
| [Image_ErrorCode OH_AuxiliaryPictureNative_SetMetadata(OH_AuxiliaryPictureNative *auxiliaryPicture, Image_MetadataType metadataType, OH_PictureMetadata *metadata)](#oh_auxiliarypicturenative_setmetadata) | Sets the metadata for an auxiliary picture. |
| [Image_ErrorCode OH_AuxiliaryPictureNative_AcquirePixelmap(OH_AuxiliaryPictureNative *auxiliaryPicture, OH_PixelmapNative **pixelmap)](#oh_auxiliarypicturenative_acquirepixelmap) | Obtains the OH_PixelmapNative object of an auxiliary picture. |
| [Image_ErrorCode OH_AuxiliaryPictureNative_Release(OH_AuxiliaryPictureNative *picture)](#oh_auxiliarypicturenative_release) | Releases the pointer to an OH_AuxiliaryPictureNative object. |
| [Image_ErrorCode OH_AuxiliaryPictureInfo_Create(OH_AuxiliaryPictureInfo **info)](#oh_auxiliarypictureinfo_create) | Creates an OH_AuxiliaryPictureInfo object. |
| [Image_ErrorCode OH_AuxiliaryPictureInfo_GetType(OH_AuxiliaryPictureInfo *info, Image_AuxiliaryPictureType *type)](#oh_auxiliarypictureinfo_gettype) | Obtains the auxiliary picture type in **OH_AuxiliaryPictureInfo**. |
| [Image_ErrorCode OH_AuxiliaryPictureInfo_SetType(OH_AuxiliaryPictureInfo *info, Image_AuxiliaryPictureType type)](#oh_auxiliarypictureinfo_settype) | Sets the auxiliary picture type in **OH_AuxiliaryPictureInfo**. |
| [Image_ErrorCode OH_AuxiliaryPictureInfo_GetSize(OH_AuxiliaryPictureInfo *info, Image_Size *size)](#oh_auxiliarypictureinfo_getsize) | Obtains the image size in **OH_AuxiliaryPictureInfo**. |
| [Image_ErrorCode OH_AuxiliaryPictureInfo_SetSize(OH_AuxiliaryPictureInfo *info, Image_Size *size)](#oh_auxiliarypictureinfo_setsize) | Sets the image size in **OH_AuxiliaryPictureInfo**. |
| [Image_ErrorCode OH_AuxiliaryPictureInfo_GetRowStride(OH_AuxiliaryPictureInfo *info, uint32_t *rowStride)](#oh_auxiliarypictureinfo_getrowstride) | Obtains the row stride in **OH_AuxiliaryPictureInfo**. |
| [Image_ErrorCode OH_AuxiliaryPictureInfo_SetRowStride(OH_AuxiliaryPictureInfo *info, uint32_t rowStride)](#oh_auxiliarypictureinfo_setrowstride) | Sets the row stride in **OH_AuxiliaryPictureInfo**. |
| [Image_ErrorCode OH_AuxiliaryPictureInfo_GetPixelFormat(OH_AuxiliaryPictureInfo *info, PIXEL_FORMAT *pixelFormat)](#oh_auxiliarypictureinfo_getpixelformat) | Obtains the pixel format in **OH_AuxiliaryPictureInfo**. |
| [Image_ErrorCode OH_AuxiliaryPictureInfo_SetPixelFormat(OH_AuxiliaryPictureInfo *info, PIXEL_FORMAT pixelFormat)](#oh_auxiliarypictureinfo_setpixelformat) | Sets the pixel format in **OH_AuxiliaryPictureInfo**. |
| [Image_ErrorCode OH_AuxiliaryPictureInfo_Release(OH_AuxiliaryPictureInfo *info)](#oh_auxiliarypictureinfo_release) | Releases the pointer to an OH_AuxiliaryPictureInfo object. |

#### Enum Description

#### Image_AuxiliaryPictureType

```
enum Image_AuxiliaryPictureType
```

**Description**

Type of the auxiliary picture.

**Since**: 13

| Enum Item | Description |
| --- | --- |
| AUXILIARY_PICTURE_TYPE_GAINMAP = 1 | Gain map, a mechanism for transforming an SDR image into an HDR image capable of adjustable display adjustment. It is a set of combinations describing how to apply gain map metadata. |
| AUXILIARY_PICTURE_TYPE_DEPTH_MAP = 2 | Depth map, which stores the depth data of an image. It captures the distance between each pixel and the camera to provide 3D scene structure. It is usually used for 3D modeling and scene comprehension. |
| AUXILIARY_PICTURE_TYPE_UNREFOCUS_MAP = 3 | Defocused portrait original image, which provides a method to emphasize background blur in portrait photographing. It helps users select a focus region in post-processing, allowing for greater creative control. |
| AUXILIARY_PICTURE_TYPE_LINEAR_MAP = 4 | Linear map, which is used to provide additional viewpoints or supplementary information. It is usually used to enhance visual effects and can contain linear representations of lighting, colors, or other visual elements in a scene. |
| AUXILIARY_PICTURE_TYPE_FRAGMENT_MAP = 5 | Fragment map, which indicates regions obscured by watermarks in the original image. It is used to remove or correct the watermark interference, thereby enhancing the image completeness and visibility. |
| OH_IMAGE_NATIVEMODULE_AUXILIARY_PICTURE_TYPE_OXY_MAP = 11 | Oxygen saturation map, which records the oxygen saturation of pixels in the face area. It can be used for skin quality analysis. Currently, it is only used as an intermediate result in the camera capture process and is not supported for encoding or decoding. **Since:** 26.0.1 |
| OH_IMAGE_NATIVEMODULE_AUXILIARY_PICTURE_TYPE_MEL_MAP = 12 | Melanin map, which records the distribution of melanin spots in the face area. It can be used for skin quality analysis. Currently, it is only used as an intermediate result in the camera capture process and is not supported for encoding or decoding. **Since:** 26.0.1 |

#### Function Description

#### OH_ComposeOptions_Create()

```
Image_ErrorCode OH_ComposeOptions_Create(OH_ComposeOptions **options)
```

**Description**

Creates an **OH_ComposeOptions** instance.

**Since**: 23

**Parameters**

| Name | Description |
| --- | --- |
| [OH_ComposeOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule-oh-composeoptions) **options | Pointer to **OH_ComposeOptions**. |

**Returns**

| Type | Description |
| --- | --- |
| [Image_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-common-h#image_errorcode) | **IMAGE_SUCCESS**: The operation is successful. **IMAGE_BAD_PARAMETER**: A parameter is incorrect. |

#### OH_ComposeOptions_SetDesiredPixelFormat()

```
Image_ErrorCode OH_ComposeOptions_SetDesiredPixelFormat(OH_ComposeOptions *options, PIXEL_FORMAT desiredPixelFormat)
```

**Description**

Sets the pixel format in **OH_ComposeOptions**.

**Since**: 23

**Parameters**

| Name | Description |
| --- | --- |
| [OH_ComposeOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule-oh-composeoptions) *options | Pointer to **OH_ComposeOptions**. |
| [PIXEL_FORMAT](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-pixelmap-native-h#pixel_format) desiredPixelFormat | Pixel format. The RGBA_1010102, YCBCR_P010, and YCRCB_P010 formats are supported. |

**Returns**

| Type | Description |
| --- | --- |
| [Image_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-common-h#image_errorcode) | **IMAGE_SUCCESS**: The operation is successful. **IMAGE_BAD_PARAMETER**: The parameter is incorrect. For example, **options** is nullptr or the passed **desiredPixelFormat** is not supported. |

#### OH_ComposeOptions_GetDesiredPixelFormat()

```
Image_ErrorCode OH_ComposeOptions_GetDesiredPixelFormat(OH_ComposeOptions *options, PIXEL_FORMAT *desiredPixelFormat)
```

**Description**

Obtains the pixel format in **OH_ComposeOptions**.

**Since**: 23

**Parameters**

| Name | Description |
| --- | --- |
| [OH_ComposeOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule-oh-composeoptions) *options | Pointer to **OH_ComposeOptions**. |
| [PIXEL_FORMAT](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-pixelmap-native-h#pixel_format) *desiredPixelFormat | Pixel format in the composition options. |

**Returns**

| Type | Description |
| --- | --- |
| [Image_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-common-h#image_errorcode) | **IMAGE_SUCCESS**: The operation is successful. **IMAGE_BAD_PARAMETER**: A parameter is incorrect. |

#### OH_ComposeOptions_Release()

```
Image_ErrorCode OH_ComposeOptions_Release(OH_ComposeOptions *options)
```

**Description**

Releases the pointer to **OH_ComposeOptions**.

**Since**: 23

**Parameters**

| Name | Description |
| --- | --- |
| [OH_ComposeOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule-oh-composeoptions) *options | Pointer to **OH_ComposeOptions**. |

**Returns**

| Type | Description |
| --- | --- |
| [Image_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-common-h#image_errorcode) | **IMAGE_SUCCESS**: The operation is successful. **IMAGE_BAD_PARAMETER**: A parameter is incorrect. |

#### OH_PictureNative_CreatePicture()

```
Image_ErrorCode OH_PictureNative_CreatePicture(OH_PixelmapNative *mainPixelmap, OH_PictureNative **picture)
```

**Description**

Creates the pointer to an OH_PictureNative object.

**Since**: 13

**Parameters**

| Name | Description |
| --- | --- |
| [OH_PixelmapNative](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule-oh-pixelmapnative) *mainPixelmap | Pointer to the OH_PixelmapNative object of the main picture. |
| [OH_PictureNative](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule-oh-picturenative) **picture | Double pointer to the OH_PictureNative object created. |

**Returns**

| Type | Description |
| --- | --- |
| [Image_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-common-h#image_errorcode) | **IMAGE_SUCCESS**: The operation is successful. **IMAGE_BAD_PARAMETER**: A parameter is incorrect. |

#### OH_PictureNative_GetMainPixelmap()

```
Image_ErrorCode OH_PictureNative_GetMainPixelmap(OH_PictureNative *picture, OH_PixelmapNative **mainPixelmap)
```

**Description**

Obtains the pointer to the OH_PixelmapNative object of a main picture.

**Since**: 13

**Parameters**

| Name | Description |
| --- | --- |
| [OH_PictureNative](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule-oh-picturenative) *picture | Pointer to an OH_PictureNative object. |
| [OH_PixelmapNative](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule-oh-pixelmapnative) **mainPixelmap | Double pointer to the OH_PixelmapNative object obtained. |

**Returns**

| Type | Description |
| --- | --- |
| [Image_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-common-h#image_errorcode) | **IMAGE_SUCCESS**: The operation is successful. **IMAGE_BAD_PARAMETER**: A parameter is incorrect. |

#### OH_PictureNative_GetHdrComposedPixelmap()

```
Image_ErrorCode OH_PictureNative_GetHdrComposedPixelmap(OH_PictureNative *picture, OH_PixelmapNative **hdrPixelmap)
```

**Description**

Obtains the pointer to the OH_PixelmapNative object of an HDR picture.

Restrictions: **picture** and **hdrPixelmap** cannot be null pointers. If the picture does not support HDR synthesis, the API returns **IMAGE_UNSUPPORTED_OPERATION**.

**Since**: 13

**Parameters**

| Name | Description |
| --- | --- |
| [OH_PictureNative](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule-oh-picturenative) *picture | Pointer to an OH_PictureNative object. |
| [OH_PixelmapNative](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule-oh-pixelmapnative) **hdrPixelmap | Double pointer to the OH_PixelmapNative object of the HDR picture. |

**Returns**

| Type | Description |
| --- | --- |
| [Image_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-common-h#image_errorcode) | **IMAGE_SUCCESS**: The operation is successful. **IMAGE_BAD_PARAMETER**: A parameter is incorrect. **IMAGE_UNSUPPORTED_OPERATION**: The operation is not supported. For example, the Picture object does not contain a gain map. |

#### OH_PictureNative_GetHdrComposedPixelmapWithOptions()

```
Image_ErrorCode OH_PictureNative_GetHdrComposedPixelmapWithOptions(OH_PictureNative *picture, OH_ComposeOptions *options, OH_PixelmapNative **hdrPixelmap)
```

**Description**

Obtains the pointer to **OH_PixelmapNative** of an HDR picture based on **OH_ComposeOptions**.

Restrictions: **picture**, **options**, and **hdrPixelmap** cannot be null pointers. If the picture does not support HDR synthesis, the API returns **IMAGE_UNSUPPORTED_OPERATION**.

**Since**: 23

**Parameters**

| Name | Description |
| --- | --- |
| [OH_PictureNative](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule-oh-picturenative) *picture | Pointer to an OH_PictureNative object. |
| [OH_ComposeOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule-oh-composeoptions) *options | Pointer to **OH_ComposeOptions**. |
| [OH_PixelmapNative](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule-oh-pixelmapnative) **hdrPixelmap | Pointer to **OH_PixelmapNative** of the obtained HDR picture. |

**Returns**

| Type | Description |
| --- | --- |
| [Image_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-common-h#image_errorcode) | **IMAGE_SUCCESS**: The operation is successful. **IMAGE_BAD_PARAMETER**: A parameter is incorrect. **IMAGE_UNSUPPORTED_OPERATION**: The operation is not supported. For example, the Picture object does not contain a gain map. |

#### OH_PictureNative_GetGainmapPixelmap()

```
Image_ErrorCode OH_PictureNative_GetGainmapPixelmap(OH_PictureNative *picture, OH_PixelmapNative **gainmapPixelmap)
```

**Description**

Obtains the pointer to the OH_PixelmapNative object of a gain map.

**Since**: 13

**Parameters**

| Name | Description |
| --- | --- |
| [OH_PictureNative](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule-oh-picturenative) *picture | Pointer to an OH_PictureNative object. |
| [OH_PixelmapNative](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule-oh-pixelmapnative) **gainmapPixelmap | Double pointer to the OH_PixelmapNative object of the gain map. |

**Returns**

| Type | Description |
| --- | --- |
| [Image_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-common-h#image_errorcode) | **IMAGE_SUCCESS**: The operation is successful. **IMAGE_BAD_PARAMETER**: A parameter is incorrect. |

#### OH_PictureNative_SetAuxiliaryPicture()

```
Image_ErrorCode OH_PictureNative_SetAuxiliaryPicture(OH_PictureNative *picture, Image_AuxiliaryPictureType type, OH_AuxiliaryPictureNative *auxiliaryPicture)
```

**Description**

Sets an auxiliary picture.

Restrictions: Neither **picture** nor **auxiliaryPicture** can be a null pointer. The value of **type** must be one of the supported auxiliary picture types and must be consistent with the auxiliary picture type of the auxiliaryPicture object.

**Since**: 13

**Parameters**

| Name | Description |
| --- | --- |
| [OH_PictureNative](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule-oh-picturenative) *picture | Pointer to an OH_PictureNative object. |
| [Image_AuxiliaryPictureType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-picture-native-h#image_auxiliarypicturetype) type | Type of the auxiliary picture. |
| [OH_AuxiliaryPictureNative](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule-oh-auxiliarypicturenative) *auxiliaryPicture | Pointer to an OH_AuxiliaryPictureNative object. |

**Returns**

| Type | Description |
| --- | --- |
| [Image_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-common-h#image_errorcode) | **IMAGE_SUCCESS**: The operation is successful. **IMAGE_BAD_PARAMETER**: A parameter is incorrect. |

#### OH_PictureNative_GetAuxiliaryPicture()

```
Image_ErrorCode OH_PictureNative_GetAuxiliaryPicture(OH_PictureNative *picture, Image_AuxiliaryPictureType type, OH_AuxiliaryPictureNative **auxiliaryPicture)
```

**Description**

Obtains an auxiliary picture by type.

Restrictions: Neither **picture** nor **auxiliaryPicture** can be a null pointer. The value of **type** must be one of the supported auxiliary picture types.

**Since**: 13

**Parameters**

| Name | Description |
| --- | --- |
| [OH_PictureNative](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule-oh-picturenative) *picture | Pointer to an OH_PictureNative object. |
| [Image_AuxiliaryPictureType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-picture-native-h#image_auxiliarypicturetype) type | Type of the auxiliary picture. |
| [OH_AuxiliaryPictureNative](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule-oh-auxiliarypicturenative) **auxiliaryPicture | Double pointer to the OH_AuxiliaryPictureNative object obtained. |

**Returns**

| Type | Description |
| --- | --- |
| [Image_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-common-h#image_errorcode) | **IMAGE_SUCCESS**: The operation is successful. **IMAGE_BAD_PARAMETER**: A parameter is incorrect. |

#### OH_PictureNative_GetMetadata()

```
Image_ErrorCode OH_PictureNative_GetMetadata(OH_PictureNative *picture, Image_MetadataType metadataType, OH_PictureMetadata **metadata)
```

**Description**

Obtains the metadata of a main picture.

Restrictions: **picture** and **metadata** cannot be null pointers. **metadataType** must be a metadata type supported by the picture. For an unsupported metadata type, **IMAGE_UNSUPPORTED_METADATA** is returned.

**Since**: 13

**Parameters**

| Name | Description |
| --- | --- |
| [OH_PictureNative](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule-oh-picturenative) *picture | Pointer to an OH_PictureNative object. |
| [Image_MetadataType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-common-h#image_metadatatype) metadataType | Metadata type. |
| [OH_PictureMetadata](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule-oh-picturemetadata) **metadata | Double pointer to the metadata. |

**Returns**

| Type | Description |
| --- | --- |
| [Image_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-common-h#image_errorcode) | **IMAGE_SUCCESS**: The operation is successful. **IMAGE_BAD_PARAMETER**: A parameter is incorrect. **IMAGE_UNSUPPORTED_METADATA**: unsupported metadata type. |

#### OH_PictureNative_SetMetadata()

```
Image_ErrorCode OH_PictureNative_SetMetadata(OH_PictureNative *picture, Image_MetadataType metadataType, OH_PictureMetadata *metadata)
```

**Description**

Sets the metadata for a main picture.

Restrictions: Neither **picture** nor **metadata** can be a null pointer. **metadataType** must be a metadata type supported by the picture.

**Since**: 13

**Parameters**

| Name | Description |
| --- | --- |
| [OH_PictureNative](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule-oh-picturenative) *picture | Pointer to an OH_PictureNative object. |
| [Image_MetadataType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-common-h#image_metadatatype) metadataType | Metadata type. |
| [OH_PictureMetadata](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule-oh-picturemetadata) *metadata | Pointer to the metadata. |

**Returns**

| Type | Description |
| --- | --- |
| [Image_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-common-h#image_errorcode) | **IMAGE_SUCCESS**: The operation is successful. **IMAGE_BAD_PARAMETER**: A parameter is incorrect. **IMAGE_UNSUPPORTED_METADATA**: unsupported metadata type. |

#### OH_PictureNative_GetAuxiliaryPictureCount()

```
Image_ErrorCode OH_PictureNative_GetAuxiliaryPictureCount(OH_PictureNative *picture, uint32_t *count)
```

**Description**

Obtains the number of auxiliary pictures.

**Since:** 26.0.0

**Parameters**

| Name | Description |
| --- | --- |
| [OH_PictureNative](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule-oh-picturenative) *picture | Pointer to the OH_PictureNative object. |
| uint32_t *count | Number of auxiliary pictures. |

**Returns**

| Type | Description |
| --- | --- |
| [Image_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-common-h#image_errorcode) | **IMAGE_SUCCESS**: The operation is successful. **IMAGE_INVALID_PARAMETER**: **picture** or **count** is a null pointer, or picture obtaining fails. |

#### OH_PictureNative_GetAuxiliaryPictureTypes()

```
Image_ErrorCode OH_PictureNative_GetAuxiliaryPictureTypes(OH_PictureNative *picture, Image_AuxiliaryPictureType *auxiliaryPictureTypes, uint32_t *count)
```

**Description**

Obtains the type of an auxiliary picture.

**Since:** 26.0.0

**Parameters**

| Name | Description |
| --- | --- |
| [OH_PictureNative](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule-oh-picturenative) *picture | Pointer to the OH_PictureNative object. |
| [Image_AuxiliaryPictureType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-picture-native-h#image_auxiliarypicturetype) *auxiliaryPictureTypes | Pointer to the array that receives the auxiliary image types. |
| uint32_t *count | For input, it is the size of the auxiliary image type array. For output, it is the actual number of auxiliary images. |

**Returns**

| Type | Description |
| --- | --- |
| [Image_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-common-h#image_errorcode) | **IMAGE_SUCCESS**: The operation is successful. **IMAGE_INVALID_PARAMETER**: **picture**, **auxiliaryPictureTypes**, or **count** is a null pointer, the image cannot be obtained, or **count** is less than the required value. |

#### OH_PictureNative_GetMetadataCount()

```
Image_ErrorCode OH_PictureNative_GetMetadataCount(OH_PictureNative *picture, uint32_t *count)
```

**Description**

Obtains the number of metadata items in a Picture object.

**Since:** 26.0.0

**Parameters**

| Name | Description |
| --- | --- |
| [OH_PictureNative](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule-oh-picturenative) *picture | Pointer to the OH_PictureNative object. |
| uint32_t *count | Number of metadata items. |

**Returns**

| Type | Description |
| --- | --- |
| [Image_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-common-h#image_errorcode) | **IMAGE_SUCCESS**: The operation is successful. **IMAGE_INVALID_PARAMETER**: **picture** or **count** is a null pointer, or picture obtaining fails. |

#### OH_PictureNative_GetMetadataTypes()

```
Image_ErrorCode OH_PictureNative_GetMetadataTypes(OH_PictureNative *picture, Image_MetadataType *metadataTypes, uint32_t *count)
```

**Description**

Obtains the metadata type in a Picture object.

**Since:** 26.0.0

**Parameters**

| Name | Description |
| --- | --- |
| [OH_PictureNative](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule-oh-picturenative) *picture | Pointer to the OH_PictureNative object. |
| [Image_MetadataType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-common-h#image_metadatatype) *metadataTypes | Pointer to the array that receives the metadata types. |
| uint32_t *count | For input, it is the size of the **metadataTypes** array. For output, it is the actual number of metadata items. |

**Returns**

| Type | Description |
| --- | --- |
| [Image_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-common-h#image_errorcode) | **IMAGE_SUCCESS**: The operation is successful. **IMAGE_INVALID_PARAMETER**: **picture**, **metadataTypes**, or **count** is a non pointer, the picture fails to be obtained, or **count** is less than the required value. |

#### OH_PictureNative_RemoveAuxiliaryPicture()

```
Image_ErrorCode OH_PictureNative_RemoveAuxiliaryPicture(OH_PictureNative *picture, Image_AuxiliaryPictureType type)
```

**Description**

Removes an auxiliary image from a Picture object.

**Since:** 26.0.0

**Parameters**

| Name | Description |
| --- | --- |
| [OH_PictureNative](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule-oh-picturenative) *picture | Pointer to the OH_PictureNative object. |
| [Image_AuxiliaryPictureType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-picture-native-h#image_auxiliarypicturetype) type | Type of the auxiliary picture to remove. |

**Returns**

| Type | Description |
| --- | --- |
| [Image_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-common-h#image_errorcode) | **IMAGE_SUCCESS**: The auxiliary picture is successfully removed or does not exist. **IMAGE_INVALID_PARAMETER**: The **picture** pointer is null, the picture failed to be obtained, or the auxiliary picture type is not supported. |

#### OH_PictureNative_RemoveMetadata()

```
Image_ErrorCode OH_PictureNative_RemoveMetadata(OH_PictureNative *picture, Image_MetadataType type)
```

**Description**

Removes metadata from a Picture object.

**Since:** 26.0.0

**Parameters**

| Name | Description |
| --- | --- |
| [OH_PictureNative](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule-oh-picturenative) *picture | Pointer to the OH_PictureNative object. |
| [Image_MetadataType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-common-h#image_metadatatype) type | Metadata type to remove. |

**Returns**

| Type | Description |
| --- | --- |
| [Image_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-common-h#image_errorcode) | **IMAGE_SUCCESS**: The metadata is successfully removed or does not exist. **IMAGE_INVALID_PARAMETER**: **picture** is a null pointer, or picture obtaining fails. **IMAGE_UNSUPPORTED_METADATA**: Unsupported metadata type. |

#### OH_PictureNative_DeepCopyWithItems()

```
Image_ErrorCode OH_PictureNative_DeepCopyWithItems(OH_PictureNative *source, const OH_PictureNative_AuxiliaryPictureCopyItem *auxiliaryPictureCopyItems, uint32_t auxiliaryPictureCopyCount, const OH_PictureNative_MetadataCopyItem *metadataCopyItems, uint32_t metadataCopyCount, Image_AuxiliaryPictureType *sourceAuxPictureAsMainPixelMap, OH_PictureNative **picture)
```

**Description**

Creates a deep copy of a PictureNative object and copies the specified auxiliary picture and metadata to the specified target type.

**Since:** 26.0.0

**Parameters**

| Name | Description |
| --- | --- |
| [OH_PictureNative](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule-oh-picturenative) *source | Pointer to the source PictureNative object, which cannot be NULL. |
| [const OH_PictureNative_AuxiliaryPictureCopyItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule-oh-picturenative-auxiliarypicturecopyitem) *auxiliaryPictureCopyItems | Auxiliary picture struct to be copied. The source and target auxiliary picture types are supported. If the value of **auxiliaryPictureCopyCount** is 0, this parameter can be NULL. |
| uint32_t auxiliaryPictureCopyCount | Number of auxiliary pictures to be copied. |
| [const OH_PictureNative_MetadataCopyItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule-oh-picturenative-metadatacopyitem) *metadataCopyItems | Metadata struct to be copied. The source and target metadata types are supported. If the value of **metadataCopyCount** is 0, this parameter can be NULL. |
| uint32_t metadataCopyCount | Number of metadata items to be copied. |
| [Image_AuxiliaryPictureType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-picture-native-h#image_auxiliarypicturetype) *sourceAuxPictureAsMainPixelMap | Specifies the auxiliary image type in the source picture that will be used as the main picture of the copied picture. If the original main picture should be used, this parameter can be NULL. |
| [OH_PictureNative](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule-oh-picturenative) **picture | Output parameter, which is used to receive the newly created PictureNative object. When the caller no longer needs the object, release it. |

**Returns**

| Type | Description |
| --- | --- |
| [Image_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-common-h#image_errorcode) | **IMAGE_SUCCESS**: The operation is successful. **IMAGE_INVALID_PARAMETER**: The **source** or **picture** pointer is null, the picture fails to be obtained or the number of pictures does not match, or the number of pictures is not zero but the corresponding array is a null pointer. **IMAGE_ALLOC_FAILED**: The memory allocation fails. |

#### OH_PictureNative_Release()

```
Image_ErrorCode OH_PictureNative_Release(OH_PictureNative *picture)
```

**Description**

Releases the pointer to an OH_PictureNative object.

**Since**: 13

**Parameters**

| Name | Description |
| --- | --- |
| [OH_PictureNative](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule-oh-picturenative) *picture | Pointer to an OH_PictureNative object. |

**Returns**

| Type | Description |
| --- | --- |
| [Image_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-common-h#image_errorcode) | **IMAGE_SUCCESS**: The operation is successful. **IMAGE_BAD_PARAMETER**: A parameter is incorrect. |

#### OH_AuxiliaryPictureNative_Create()

```
Image_ErrorCode OH_AuxiliaryPictureNative_Create(uint8_t *data, size_t dataLength, Image_Size *size, Image_AuxiliaryPictureType type, OH_AuxiliaryPictureNative **auxiliaryPicture)
```

**Description**

Creates the pointer to an OH_AuxiliaryPictureNative object. This API supports only continuous pixel data whose [PIXEL_FORMAT](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-pixelmap-native-h#pixel_format) is BGRA_8888 and creates an auxiliary picture in RGBA_8888 format.

**Since**: 13

**Parameters**

| Name | Description |
| --- | --- |
| uint8_t *data | Pointer to the image data. |
| size_t dataLength | Length of the image data. |
| [Image_Size](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule-image-size) *size | Pointer to the size of the auxiliary picture. |
| [Image_AuxiliaryPictureType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-picture-native-h#image_auxiliarypicturetype) type | Type of the auxiliary picture. |
| [OH_AuxiliaryPictureNative](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule-oh-auxiliarypicturenative) **auxiliaryPicture | Double pointer to the OH_AuxiliaryPictureNative object created. |

**Returns**

| Type | Description |
| --- | --- |
| [Image_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-common-h#image_errorcode) | **IMAGE_SUCCESS**: The operation is successful. **IMAGE_BAD_PARAMETER**: A parameter is incorrect. |

#### OH_AuxiliaryPictureNative_WritePixels()

```
Image_ErrorCode OH_AuxiliaryPictureNative_WritePixels(OH_AuxiliaryPictureNative *auxiliaryPicture, uint8_t *source, size_t bufferSize)
```

**Description**

Reads pixels in the buffer and writes the result to an auxiliary picture.

Restrictions: **auxiliaryPicture** and **source** must not be null pointers. **bufferSize** must match the size of the pixel data to be written.

**Since**: 13

**Parameters**

| Name | Description |
| --- | --- |
| [OH_AuxiliaryPictureNative](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule-oh-auxiliarypicturenative) *auxiliaryPicture | Pointer to an OH_AuxiliaryPictureNative object. |
| uint8_t *source | Pixels to be written. |
| size_t bufferSize | Buffer size. |

**Returns**

| Type | Description |
| --- | --- |
| [Image_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-common-h#image_errorcode) | **IMAGE_SUCCESS**: The operation is successful. **IMAGE_BAD_PARAMETER**: A parameter is incorrect. **IMAGE_ALLOC_FAILED**: memory allocation failure. **IMAGE_COPY_FAILED**: memory copy failure. |

#### OH_AuxiliaryPictureNative_ReadPixels()

```
Image_ErrorCode OH_AuxiliaryPictureNative_ReadPixels(OH_AuxiliaryPictureNative *auxiliaryPicture, uint8_t *destination, size_t *bufferSize)
```

**Description**

Reads pixels of an auxiliary picture and writes the result to the buffer.

Restrictions: **auxiliaryPicture**, **destination**, and **bufferSize** cannot be null pointers. **bufferSize** must indicate the size of the writable buffer for **destination**. After the API is successfully called, **bufferSize** is updated to the size of the actually read data.

**Since**: 13

**Parameters**

| Name | Description |
| --- | --- |
| [OH_AuxiliaryPictureNative](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule-oh-auxiliarypicturenative) *auxiliaryPicture | Pointer to an OH_AuxiliaryPictureNative object. |
| uint8_t *destination | Pointer to the buffer to which the pixels of the auxiliary data will be written. |
| size_t *bufferSize | Pointer to the buffer size. |

**Returns**

| Type | Description |
| --- | --- |
| [Image_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-common-h#image_errorcode) | **IMAGE_SUCCESS**: The operation is successful. **IMAGE_BAD_PARAMETER**: A parameter is incorrect. **IMAGE_ALLOC_FAILED**: memory allocation failure. **IMAGE_COPY_FAILED**: memory copy failure. |

#### OH_AuxiliaryPictureNative_GetType()

```
Image_ErrorCode OH_AuxiliaryPictureNative_GetType(OH_AuxiliaryPictureNative *auxiliaryPicture, Image_AuxiliaryPictureType *type)
```

**Description**

Obtains the type of an auxiliary picture.

**Since**: 13

**Parameters**

| Name | Description |
| --- | --- |
| [OH_AuxiliaryPictureNative](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule-oh-auxiliarypicturenative) *auxiliaryPicture | Pointer to an OH_AuxiliaryPictureNative object. |
| [Image_AuxiliaryPictureType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-picture-native-h#image_auxiliarypicturetype) *type | Pointer to the auxiliary picture type. |

**Returns**

| Type | Description |
| --- | --- |
| [Image_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-common-h#image_errorcode) | **IMAGE_SUCCESS**: The operation is successful. **IMAGE_BAD_PARAMETER**: A parameter is incorrect. |

#### OH_AuxiliaryPictureNative_GetInfo()

```
Image_ErrorCode OH_AuxiliaryPictureNative_GetInfo(OH_AuxiliaryPictureNative *auxiliaryPicture, OH_AuxiliaryPictureInfo **info)
```

**Description**

Obtains the information of an auxiliary picture.

Resource management: The OH_AuxiliaryPictureInfo object returned by the API is managed by the caller and must be released using OH_AuxiliaryPictureInfo_Release() after use.

**Since**: 13

**Parameters**

| Name | Description |
| --- | --- |
| [OH_AuxiliaryPictureNative](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule-oh-auxiliarypicturenative) *auxiliaryPicture | Pointer to an OH_AuxiliaryPictureNative object. |
| [OH_AuxiliaryPictureInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule-oh-auxiliarypictureinfo) **info | Double pointer to the auxiliary picture information. |

**Returns**

| Type | Description |
| --- | --- |
| [Image_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-common-h#image_errorcode) | **IMAGE_SUCCESS**: The operation is successful. **IMAGE_BAD_PARAMETER**: A parameter is incorrect. |

#### OH_AuxiliaryPictureNative_SetInfo()

```
Image_ErrorCode OH_AuxiliaryPictureNative_SetInfo(OH_AuxiliaryPictureNative *auxiliaryPicture, OH_AuxiliaryPictureInfo *info)
```

**Description**

Sets the information for an auxiliary picture.

Resource management: The API reads and saves the information value in OH_AuxiliaryPictureInfo. After the API is called, the caller still needs to manage the lifecycle of the OH_AuxiliaryPictureInfo object.

**Since**: 13

**Parameters**

| Name | Description |
| --- | --- |
| [OH_AuxiliaryPictureNative](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule-oh-auxiliarypicturenative) *auxiliaryPicture | Pointer to an OH_AuxiliaryPictureNative object. |
| [OH_AuxiliaryPictureInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule-oh-auxiliarypictureinfo) *info | Pointer to the auxiliary picture information. |

**Returns**

| Type | Description |
| --- | --- |
| [Image_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-common-h#image_errorcode) | **IMAGE_SUCCESS**: The operation is successful. **IMAGE_BAD_PARAMETER**: A parameter is incorrect. |

#### OH_AuxiliaryPictureNative_GetMetadata()

```
Image_ErrorCode OH_AuxiliaryPictureNative_GetMetadata(OH_AuxiliaryPictureNative *auxiliaryPicture, Image_MetadataType metadataType, OH_PictureMetadata **metadata)
```

**Description**

Obtains the metadata of an auxiliary picture.

**Since**: 13

**Parameters**

| Name | Description |
| --- | --- |
| [OH_AuxiliaryPictureNative](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule-oh-auxiliarypicturenative) *auxiliaryPicture | Pointer to an OH_AuxiliaryPictureNative object. |
| [Image_MetadataType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-common-h#image_metadatatype) metadataType | Metadata type. |
| [OH_PictureMetadata](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule-oh-picturemetadata) **metadata | Double pointer to the metadata. |

**Returns**

| Type | Description |
| --- | --- |
| [Image_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-common-h#image_errorcode) | **IMAGE_SUCCESS**: The operation is successful. **IMAGE_BAD_PARAMETER**: A parameter is incorrect. **IMAGE_UNSUPPORTED_METADATA**: unsupported metadata type, or mismatch between the metadata type and the auxiliary picture type. |

#### OH_AuxiliaryPictureNative_SetMetadata()

```
Image_ErrorCode OH_AuxiliaryPictureNative_SetMetadata(OH_AuxiliaryPictureNative *auxiliaryPicture, Image_MetadataType metadataType, OH_PictureMetadata *metadata)
```

**Description**

Sets the metadata for an auxiliary picture.

**Since**: 13

**Parameters**

| Name | Description |
| --- | --- |
| [OH_AuxiliaryPictureNative](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule-oh-auxiliarypicturenative) *auxiliaryPicture | Pointer to an OH_AuxiliaryPictureNative object. |
| [Image_MetadataType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-common-h#image_metadatatype) metadataType | Metadata type. |
| [OH_PictureMetadata](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule-oh-picturemetadata) *metadata | Pointer to the metadata. |

**Returns**

| Type | Description |
| --- | --- |
| [Image_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-common-h#image_errorcode) | **IMAGE_SUCCESS**: The operation is successful. **IMAGE_BAD_PARAMETER**: A parameter is incorrect. **IMAGE_UNSUPPORTED_METADATA**: unsupported metadata type, or mismatch between the metadata type and the auxiliary picture type. |

#### OH_AuxiliaryPictureNative_AcquirePixelmap()

```
Image_ErrorCode OH_AuxiliaryPictureNative_AcquirePixelmap(OH_AuxiliaryPictureNative *auxiliaryPicture, OH_PixelmapNative **pixelmap)
```

**Description**

Obtains the OH_PixelmapNative object of an auxiliary picture.

**Since:** 26.0.0

**Parameters**

| Name | Description |
| --- | --- |
| [OH_AuxiliaryPictureNative](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule-oh-auxiliarypicturenative) *auxiliaryPicture | Pointer to the OH_AuxiliaryPictureNative object. |
| [OH_PixelmapNative](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule-oh-pixelmapnative) **pixelmap | Output parameter, which is used to receive the address of the obtained OH_PixelmapNative object. |

**Returns**

| Type | Description |
| --- | --- |
| [Image_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-common-h#image_errorcode) | **IMAGE_SUCCESS**: The operation is successful. **IMAGE_INVALID_PARAMETER**: **auxiliaryPicture** or **pixelmap** is a null pointer. **IMAGE_GET_IMAGE_DATA_FAILED**: The auxiliary picture or pixel data cannot be obtained. **IMAGE_ALLOC_FAILED**: The memory allocation fails. |

#### OH_AuxiliaryPictureNative_Release()

```
Image_ErrorCode OH_AuxiliaryPictureNative_Release(OH_AuxiliaryPictureNative *picture)
```

**Description**

Releases the pointer to an OH_AuxiliaryPictureNative object.

**Since**: 13

**Parameters**

| Name | Description |
| --- | --- |
| [OH_AuxiliaryPictureNative](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule-oh-auxiliarypicturenative) *picture | Pointer to an OH_AuxiliaryPictureNative object. |

**Returns**

| Type | Description |
| --- | --- |
| [Image_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-common-h#image_errorcode) | **IMAGE_SUCCESS**: The operation is successful. **IMAGE_BAD_PARAMETER**: A parameter is incorrect. |

#### OH_AuxiliaryPictureInfo_Create()

```
Image_ErrorCode OH_AuxiliaryPictureInfo_Create(OH_AuxiliaryPictureInfo **info)
```

**Description**

Creates an OH_AuxiliaryPictureInfo object.

**Since**: 13

**Parameters**

| Name | Description |
| --- | --- |
| [OH_AuxiliaryPictureInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule-oh-auxiliarypictureinfo) **info | Double pointer to the OH_AuxiliaryPictureInfo object created. |

**Returns**

| Type | Description |
| --- | --- |
| [Image_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-common-h#image_errorcode) | **IMAGE_SUCCESS**: The operation is successful. **IMAGE_BAD_PARAMETER**: A parameter is incorrect. |

#### OH_AuxiliaryPictureInfo_GetType()

```
Image_ErrorCode OH_AuxiliaryPictureInfo_GetType(OH_AuxiliaryPictureInfo *info, Image_AuxiliaryPictureType *type)
```

**Description**

Obtains the auxiliary picture type in **OH_AuxiliaryPictureInfo**.

**Since**: 13

**Parameters**

| Name | Description |
| --- | --- |
| [OH_AuxiliaryPictureInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule-oh-auxiliarypictureinfo) *info | Pointer to the OH_AuxiliaryPictureInfo object. |
| [Image_AuxiliaryPictureType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-picture-native-h#image_auxiliarypicturetype) *type | Pointer to the type of the auxiliary picture. |

**Returns**

| Type | Description |
| --- | --- |
| [Image_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-common-h#image_errorcode) | **IMAGE_SUCCESS**: The operation is successful. **IMAGE_BAD_PARAMETER**: A parameter is incorrect. |

#### OH_AuxiliaryPictureInfo_SetType()

```
Image_ErrorCode OH_AuxiliaryPictureInfo_SetType(OH_AuxiliaryPictureInfo *info, Image_AuxiliaryPictureType type)
```

**Description**

Sets the auxiliary picture type in **OH_AuxiliaryPictureInfo**.

**Since**: 13

**Parameters**

| Name | Description |
| --- | --- |
| [OH_AuxiliaryPictureInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule-oh-auxiliarypictureinfo) *info | Pointer to the OH_AuxiliaryPictureInfo object. |
| [Image_AuxiliaryPictureType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-picture-native-h#image_auxiliarypicturetype) type | Type of the auxiliary picture. |

**Returns**

| Type | Description |
| --- | --- |
| [Image_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-common-h#image_errorcode) | **IMAGE_SUCCESS**: The operation is successful. **IMAGE_BAD_PARAMETER**: A parameter is incorrect. |

#### OH_AuxiliaryPictureInfo_GetSize()

```
Image_ErrorCode OH_AuxiliaryPictureInfo_GetSize(OH_AuxiliaryPictureInfo *info, Image_Size *size)
```

**Description**

Obtains the image size in **OH_AuxiliaryPictureInfo**.

**Since**: 13

**Parameters**

| Name | Description |
| --- | --- |
| [OH_AuxiliaryPictureInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule-oh-auxiliarypictureinfo) *info | Pointer to the OH_AuxiliaryPictureInfo object. |
| [Image_Size](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule-image-size) *size | Pointer to the size. |

**Returns**

| Type | Description |
| --- | --- |
| [Image_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-common-h#image_errorcode) | **IMAGE_SUCCESS**: The operation is successful. **IMAGE_BAD_PARAMETER**: A parameter is incorrect. |

#### OH_AuxiliaryPictureInfo_SetSize()

```
Image_ErrorCode OH_AuxiliaryPictureInfo_SetSize(OH_AuxiliaryPictureInfo *info, Image_Size *size)
```

**Description**

Sets the image size in **OH_AuxiliaryPictureInfo**.

**Since**: 13

**Parameters**

| Name | Description |
| --- | --- |
| [OH_AuxiliaryPictureInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule-oh-auxiliarypictureinfo) *info | Pointer to the OH_AuxiliaryPictureInfo object. |
| [Image_Size](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule-image-size) *size | Pointer to the size. |

**Returns**

| Type | Description |
| --- | --- |
| [Image_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-common-h#image_errorcode) | **IMAGE_SUCCESS**: The operation is successful. **IMAGE_BAD_PARAMETER**: A parameter is incorrect. |

#### OH_AuxiliaryPictureInfo_GetRowStride()

```
Image_ErrorCode OH_AuxiliaryPictureInfo_GetRowStride(OH_AuxiliaryPictureInfo *info, uint32_t *rowStride)
```

**Description**

Obtains the row stride in **OH_AuxiliaryPictureInfo**.

**Since**: 13

**Parameters**

| Name | Description |
| --- | --- |
| [OH_AuxiliaryPictureInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule-oh-auxiliarypictureinfo) *info | Pointer to the OH_AuxiliaryPictureInfo object. |
| uint32_t *rowStride | Pointer to the row stride, which is the space occupied by each row of pixels in memory. |

**Returns**

| Type | Description |
| --- | --- |
| [Image_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-common-h#image_errorcode) | **IMAGE_SUCCESS**: The operation is successful. **IMAGE_BAD_PARAMETER**: A parameter is incorrect. |

#### OH_AuxiliaryPictureInfo_SetRowStride()

```
Image_ErrorCode OH_AuxiliaryPictureInfo_SetRowStride(OH_AuxiliaryPictureInfo *info, uint32_t rowStride)
```

**Description**

Sets the row stride in **OH_AuxiliaryPictureInfo**.

**Since**: 13

**Parameters**

| Name | Description |
| --- | --- |
| [OH_AuxiliaryPictureInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule-oh-auxiliarypictureinfo) *info | Pointer to the OH_AuxiliaryPictureInfo object. |
| uint32_t rowStride | Row stride, which is the space occupied by each row of pixels in memory. |

**Returns**

| Type | Description |
| --- | --- |
| [Image_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-common-h#image_errorcode) | **IMAGE_SUCCESS**: The operation is successful. **IMAGE_BAD_PARAMETER**: A parameter is incorrect. |

#### OH_AuxiliaryPictureInfo_GetPixelFormat()

```
Image_ErrorCode OH_AuxiliaryPictureInfo_GetPixelFormat(OH_AuxiliaryPictureInfo *info, PIXEL_FORMAT *pixelFormat)
```

**Description**

Obtains the pixel format in **OH_AuxiliaryPictureInfo**.

**Since**: 13

**Parameters**

| Name | Description |
| --- | --- |
| [OH_AuxiliaryPictureInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule-oh-auxiliarypictureinfo) *info | Pointer to the OH_AuxiliaryPictureInfo object. |
| [PIXEL_FORMAT](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-pixelmap-native-h#pixel_format) *pixelFormat | Pointer to the pixel format obtained. |

**Returns**

| Type | Description |
| --- | --- |
| [Image_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-common-h#image_errorcode) | **IMAGE_SUCCESS**: The operation is successful. **IMAGE_BAD_PARAMETER**: A parameter is incorrect. |

#### OH_AuxiliaryPictureInfo_SetPixelFormat()

```
Image_ErrorCode OH_AuxiliaryPictureInfo_SetPixelFormat(OH_AuxiliaryPictureInfo *info, PIXEL_FORMAT pixelFormat)
```

**Description**

Sets the pixel format in **OH_AuxiliaryPictureInfo**.

**Since**: 13

**Parameters**

| Name | Description |
| --- | --- |
| [OH_AuxiliaryPictureInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule-oh-auxiliarypictureinfo) *info | Pointer to the OH_AuxiliaryPictureInfo object. |
| [PIXEL_FORMAT](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-pixelmap-native-h#pixel_format) pixelFormat | Pixel format. |

**Returns**

| Type | Description |
| --- | --- |
| [Image_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-common-h#image_errorcode) | **IMAGE_SUCCESS**: The operation is successful. **IMAGE_BAD_PARAMETER**: A parameter is incorrect. |

#### OH_AuxiliaryPictureInfo_Release()

```
Image_ErrorCode OH_AuxiliaryPictureInfo_Release(OH_AuxiliaryPictureInfo *info)
```

**Description**

Releases the pointer to an OH_AuxiliaryPictureInfo object.

**Since**: 13

**Parameters**

| Name | Description |
| --- | --- |
| [OH_AuxiliaryPictureInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule-oh-auxiliarypictureinfo) *info | Pointer to the OH_AuxiliaryPictureInfo object. |

**Returns**

| Type | Description |
| --- | --- |
| [Image_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-common-h#image_errorcode) | **IMAGE_SUCCESS**: The operation is successful. **IMAGE_BAD_PARAMETER**: A parameter is incorrect. |

---
title: "OH_PackingOptions"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule-oh-packingoptions
fileName: capi-image-nativemodule-oh-packingoptions
lang: en
section: "Guides and API references > API references > Media > Image Kit > C APIs > Structs"
updated: "2026-12-02 11:54:39"
---
# OH_PackingOptions

```
typedef struct OH_PackingOptions OH_PackingOptions
```

#### Overview

OH_PackingOptions is an image encoding option struct encapsulated at the native layer. It cannot be manipulated directly; instead, functions shall be called to create and release the struct, and operate on its specific fields.

To create an OH_PackingOptions object, call [OH_PackingOptions_Create](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-packer-native-h#oh_packingoptions_create).

To release an OH_PackingOptions object, call [OH_PackingOptions_Release](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-packer-native-h#oh_packingoptions_release).

Usage restrictions: OH_PackingOptions is used to configure encoding parameters for ImageSource, PixelMap, or Picture.

- For ImageSource encoding, pass it to [OH_ImagePackerNative_PackToDataFromImageSource](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-packer-native-h#oh_imagepackernative_packtodatafromimagesource) or [OH_ImagePackerNative_PackToFileFromImageSource](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-packer-native-h#oh_imagepackernative_packtofilefromimagesource).
- For PixelMap encoding, pass it to [OH_ImagePackerNative_PackToDataFromPixelmap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-packer-native-h#oh_imagepackernative_packtodatafrompixelmap) or [OH_ImagePackerNative_PackToFileFromPixelmap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-packer-native-h#oh_imagepackernative_packtofilefrompixelmap).
- For Picture encoding, pass it to [OH_ImagePackerNative_PackToDataFromPicture](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-packer-native-h#oh_imagepackernative_packtodatafrompicture) or [OH_ImagePackerNative_PackToFileFromPicture](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-packer-native-h#oh_imagepackernative_packtofilefrompicture).
- For PixelMap sequence encoding, use [OH_PackingOptionsForSequence](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule-oh-packingoptionsforsequence).

Resource management: Releasing an OH_ImagePackerNative object does not automatically release the OH_PackingOptions object. After OH_PackingOptions is no longer needed, call [OH_PackingOptions_Release](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-packer-native-h#oh_packingoptions_release) to release it. Once released, it must not be passed to image encoding APIs or used with its field getter and setter functions.

The table below describes the content and operation mode of the OH_PackingOptions struct.

| Field Type | Field Name | Field Description | Field Getter Function | Field Setter Function |
| --- | --- | --- | --- | --- |
| [Image_MimeType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule-image-string) | mimeType | MIME type of the target encoding format. ImageSource or PixelMap encoding supports image/jpeg, image/webp, image/png, image/heic or image/heif, image/sdr_astc_4x4, image/sdr_sut_superfast_4x4, and image/hdr_astc_4x4; Picture encoding supports image/jpeg, image/heic or image/heif. The actual supported range is subject to the result returned by [OH_ImagePackerNative_GetSupportedFormats](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-packer-native-h#oh_imagepackernative_getsupportedformats). | [OH_PackingOptions_GetMimeType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-packer-native-h#oh_packingoptions_getmimetype), [OH_PackingOptions_GetMimeTypeWithNull](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-packer-native-h#oh_packingoptions_getmimetypewithnull) | [OH_PackingOptions_SetMimeType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-packer-native-h#oh_packingoptions_setmimetype) |
| uint32_t | quality | Encoding quality. The actual encoding effect depends on the target encoding format. | [OH_PackingOptions_GetQuality](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-packer-native-h#oh_packingoptions_getquality) | [OH_PackingOptions_SetQuality](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-packer-native-h#oh_packingoptions_setquality) |
| bool | needsPackProperties | Whether to encode image properties, such as Exif. | [OH_PackingOptions_GetNeedsPackProperties](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-packer-native-h#oh_packingoptions_getneedspackproperties) | [OH_PackingOptions_SetNeedsPackProperties](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-packer-native-h#oh_packingoptions_setneedspackproperties) |
| int32_t | desiredDynamicRange | Desired image dynamic range during encoding. For details about the values, see [IMAGE_PACKER_DYNAMIC_RANGE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-packer-native-h#image_packer_dynamic_range). | [OH_PackingOptions_GetDesiredDynamicRange](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-packer-native-h#oh_packingoptions_getdesireddynamicrange) | [OH_PackingOptions_SetDesiredDynamicRange](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-packer-native-h#oh_packingoptions_setdesireddynamicrange) |

- When setting the MIME type via OH_PackingOptions_SetMimeType, the API copies the passed format->data and does not hold the data pointer passed by the caller.
- When obtaining the MIME type via OH_PackingOptions_GetMimeType or OH_PackingOptions_GetMimeTypeWithNull, format.data returned on success is allocated by the API, and the caller should use free() to release it after use.

**Since**: 12

**Related module**: [Image_NativeModule](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule)

**Header file**: [image_packer_native.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-packer-native-h)

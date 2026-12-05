---
title: "OH_ImagePackerNative"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule-oh-imagepackernative
fileName: capi-image-nativemodule-oh-imagepackernative
lang: en
section: "Guides and API references > API references > Media > Image Kit > C APIs > Structs"
updated: "2026-12-02 11:54:35"
---
# OH_ImagePackerNative

```
typedef struct OH_ImagePackerNative OH_ImagePackerNative
```

#### Overview

OH_ImagePackerNative is used to encode an ImageSource, PixelMap, Picture, or PixelMap sequence into image data or a file.

Use the [OH_ImagePackerNative_Create](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-packer-native-h#oh_imagepackernative_create) function to create an OH_ImagePackerNative object.

Use the [OH_ImagePackerNative_Release](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-packer-native-h#oh_imagepackernative_release) function to release an OH_ImagePackerNative object.

Resource management: After OH_ImagePackerNative is used, call [OH_ImagePackerNative_Release](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-packer-native-h#oh_imagepackernative_release) to release it. Releasing an OH_ImagePackerNative object does not release the OH_PackingOptions, OH_PackingOptionsForSequence, OH_ImageSourceNative, OH_PixelmapNative, or OH_PictureNative object.

The encoding methods supported by OH_ImagePackerNative are as follows.

| Input Object | Output Location | Encoding Function | Description |
| --- | --- | --- | --- |
| [OH_ImageSourceNative](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule-oh-imagesourcenative) | Data buffer | [OH_ImagePackerNative_PackToDataFromImageSource](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-packer-native-h#oh_imagepackernative_packtodatafromimagesource) | Encodes an ImageSource to data in the specified format. |
| [OH_PixelmapNative](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule-oh-pixelmapnative) | Data buffer | [OH_ImagePackerNative_PackToDataFromPixelmap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-packer-native-h#oh_imagepackernative_packtodatafrompixelmap) | Encodes a PixelMap to data in the specified format. |
| [OH_PictureNative](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule-oh-picturenative) | Data buffer | [OH_ImagePackerNative_PackToDataFromPicture](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-packer-native-h#oh_imagepackernative_packtodatafrompicture) | Encodes a Picture to data in the specified format. Only JPEG and HEIF are supported. |
| OH_PixelmapNative array | Data buffer | [OH_ImagePackerNative_PackToDataFromPixelmapSequence](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-packer-native-h#oh_imagepackernative_packtodatafrompixelmapsequence) | Encodes a PixelMap sequence to data in GIF format. |
| [OH_ImageSourceNative](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule-oh-imagesourcenative) | File descriptor | [OH_ImagePackerNative_PackToFileFromImageSource](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-packer-native-h#oh_imagepackernative_packtofilefromimagesource) | Encodes an ImageSource to a file. |
| [OH_PixelmapNative](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule-oh-pixelmapnative) | File descriptor | [OH_ImagePackerNative_PackToFileFromPixelmap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-packer-native-h#oh_imagepackernative_packtofilefrompixelmap) | Encodes a PixelMap to a file. |
| [OH_PictureNative](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule-oh-picturenative) | File descriptor | [OH_ImagePackerNative_PackToFileFromPicture](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-packer-native-h#oh_imagepackernative_packtofilefrompicture) | Encodes a Picture to a file. Only JPEG and HEIF are supported. |
| OH_PixelmapNative array | File descriptor | [OH_ImagePackerNative_PackToFileFromPixelmapSequence](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-packer-native-h#oh_imagepackernative_packtofilefrompixelmapsequence) | Encodes a PixelMap sequence to GIF format and writes it to a file. |

To obtain the image formats supported for encoding, use the [OH_ImagePackerNative_GetSupportedFormats](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-packer-native-h#oh_imagepackernative_getsupportedformats) function.

**Since**: 12

**Related module**: [Image_NativeModule](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule)

**Header file**: [image_packer_native.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-packer-native-h)

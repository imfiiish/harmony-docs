---
title: "OH_DecodingOptionsForPicture"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule-oh-decodingoptionsforpicture
fileName: capi-image-nativemodule-oh-decodingoptionsforpicture
lang: en
section: "Guides and API references > API references > Media > Image Kit > C APIs > Structs"
updated: "2026-12-02 11:54:03"
---
# OH_DecodingOptionsForPicture

```
struct OH_DecodingOptionsForPicture
```

#### Overview

Picture decoding options struct.

Create an OH_DecodingOptionsForPicture object using the [OH_DecodingOptionsForPicture_Create](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-source-native-h#oh_decodingoptionsforpicture_create) function.

Release an OH_DecodingOptionsForPicture object using the [OH_DecodingOptionsForPicture_Release](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-source-native-h#oh_decodingoptionsforpicture_release) function.

Resource management: Releasing an OH_ImageSourceNative object or a decoded OH_PictureNative object does not automatically release the OH_DecodingOptionsForPicture object. After an OH_DecodingOptionsForPicture object is released, it should not be passed to Picture decoding APIs or used to call its field getter and setter APIs.

The content and operations of the OH_DecodingOptionsForPicture struct are as follows.

| Field Type | Field Name | Field Description | Default Value | Field Getter Function | Field Setter Function |
| --- | --- | --- | --- | --- | --- |
| [Image_AuxiliaryPictureType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-picture-native-h#image_auxiliarypicturetype) array | desiredAuxiliaryPictures | Types of auxiliary pictures expected to be included in the Picture decoding result. It can be used to decode only the auxiliary pictures required by the caller, such as gain maps and depth maps. | Empty set, meaning no auxiliary picture type is specified. When decoding a Picture, all supported auxiliary picture types are processed. | [OH_DecodingOptionsForPicture_GetDesiredAuxiliaryPictures](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-source-native-h#oh_decodingoptionsforpicture_getdesiredauxiliarypictures) | [OH_DecodingOptionsForPicture_SetDesiredAuxiliaryPictures](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-source-native-h#oh_decodingoptionsforpicture_setdesiredauxiliarypictures) |

**Since**: 13

**Related module**: [Image_NativeModule](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule)

**Header file**: [image_source_native.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-source-native-h)

**Related development guide:** [Decoding Multi-Image Objects Using Image_NativeModule](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/image-source-picture-c)

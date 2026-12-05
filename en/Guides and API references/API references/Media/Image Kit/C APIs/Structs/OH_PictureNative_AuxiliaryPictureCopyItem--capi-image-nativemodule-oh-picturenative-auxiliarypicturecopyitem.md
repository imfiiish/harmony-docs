---
title: "OH_PictureNative_AuxiliaryPictureCopyItem"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule-oh-picturenative-auxiliarypicturecopyitem
fileName: capi-image-nativemodule-oh-picturenative-auxiliarypicturecopyitem
lang: en
section: "Guides and API references > API references > Media > Image Kit > C APIs > Structs"
updated: "2026-12-02 11:54:46"
---
# OH_PictureNative_AuxiliaryPictureCopyItem

```
typedef struct OH_PictureNative_AuxiliaryPictureCopyItem {...} OH_PictureNative_AuxiliaryPictureCopyItem
```

#### Overview

This struct is used to specify the copy rule for auxiliary pictures when creating a deep copy of a PictureNative object. It describes how to copy an auxiliary picture from one type to another.

**Since:** 26.0.0

**Related module:** [Image_NativeModule](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule)

**Header file:** [picture_native.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-picture-native-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [Image_AuxiliaryPictureType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-picture-native-h#image_auxiliarypicturetype) srcType | Source auxiliary picture type, which specifies the type of auxiliary picture to copy from the source image. **Since:** 26.0.0 |
| [Image_AuxiliaryPictureType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-picture-native-h#image_auxiliarypicturetype) dstType | Destination auxiliary picture type, which specifies the type in which the copied auxiliary picture is stored in the destination image. **Since:** 26.0.0 |

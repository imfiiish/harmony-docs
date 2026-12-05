---
title: "OhosImageSourceInfo"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-ohosimagesourceinfo
fileName: capi-image-ohosimagesourceinfo
lang: en
section: "Guides and API references > API references > Media > Image Kit > C APIs > Structs"
updated: "2026-12-02 11:54:44"
---
# OhosImageSourceInfo

```
struct OhosImageSourceInfo {...}
```

#### Overview

The struct describes the image source information, which is obtained by calling [OH_ImageSource_GetImageInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-source-mdk-h#oh_imagesource_getimageinfo).

**Since**: 10

**Related module**: [Image](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image)

**Header file**: [image_source_mdk.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-source-mdk-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| int32_t pixelFormat | Pixel format of the image source. It is set by calling [OH_ImageSource_CreateFromUri](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-source-mdk-h#oh_imagesource_createfromuri), [OH_ImageSource_CreateFromFd](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-source-mdk-h#oh_imagesource_createfromfd), or [OH_ImageSource_CreateFromData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-source-mdk-h#oh_imagesource_createfromdata). |
| int32_t colorSpace | Color space of the image source. |
| int32_t alphaType | Alpha type of the image source. |
| int32_t density | Image density of the image source. It is set by calling [OH_ImageSource_CreateFromUri](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-source-mdk-h#oh_imagesource_createfromuri), [OH_ImageSource_CreateFromFd](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-source-mdk-h#oh_imagesource_createfromfd), or [OH_ImageSource_CreateFromData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-source-mdk-h#oh_imagesource_createfromdata). |
| struct [OhosImageSize](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-ohosimagesize) size | Pixel width and height of the image source. |

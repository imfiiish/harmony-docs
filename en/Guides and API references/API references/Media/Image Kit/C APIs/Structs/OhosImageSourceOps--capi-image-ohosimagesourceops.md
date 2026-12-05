---
title: "OhosImageSourceOps"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-ohosimagesourceops
fileName: capi-image-ohosimagesourceops
lang: en
section: "Guides and API references > API references > Media > Image Kit > C APIs > Structs"
updated: "2026-12-02 11:54:44"
---
# OhosImageSourceOps

```
struct OhosImageSourceOps {...}
```

#### Overview

The struct describes the image source options. It is used in [OH_ImageSource_CreateFromUri](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-source-mdk-h#oh_imagesource_createfromuri), [OH_ImageSource_CreateFromFd](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-source-mdk-h#oh_imagesource_createfromfd), [OH_ImageSource_CreateFromData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-source-mdk-h#oh_imagesource_createfromdata), and [OH_ImageSource_CreateIncremental](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-source-mdk-h#oh_imagesource_createincremental).

**Since**: 10

**Related module**: [Image](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image)

**Header file**: [image_source_mdk.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-source-mdk-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| int32_t density | Pixel density of the image source. |
| int32_t pixelFormat | Pixel format of the image source. It is usually used to describe the YUV buffer. |
| struct [OhosImageSize](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-ohosimagesize) size | Pixel width and height of the image source. |

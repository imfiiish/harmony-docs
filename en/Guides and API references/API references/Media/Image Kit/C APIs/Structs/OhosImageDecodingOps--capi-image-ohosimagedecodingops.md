---
title: "OhosImageDecodingOps"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-ohosimagedecodingops
fileName: capi-image-ohosimagedecodingops
lang: en
section: "Guides and API references > API references > Media > Image Kit > C APIs > Structs"
updated: "2026-12-02 11:54:44"
---
# OhosImageDecodingOps

```
struct OhosImageDecodingOps {...}
```

#### Overview

The struct describes the options for decoding an image source. It is used in [OH_ImageSource_CreatePixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-source-mdk-h#oh_imagesource_createpixelmap) and [OH_ImageSource_CreatePixelMapList](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-source-mdk-h#oh_imagesource_createpixelmaplist).

**Since**: 10

**Related module**: [Image](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image)

**Header file**: [image_source_mdk.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-source-mdk-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| int8_t editable | Whether the output PixelMap is editable. |
| int32_t pixelFormat | Pixel format of the output PixelMap. |
| int32_t fitDensity | Pixel density of the output PixelMap. |
| uint32_t index | Decoding index of the ImageSource. |
| uint32_t sampleSize | Size of the sample. |
| uint32_t rotate | Decoding rotation options. |
| struct [OhosImageSize](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-ohosimagesize) size | Pixel width and height of the output PixelMap. |
| struct [OhosImageRegion](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-ohosimageregion) region | Pixel range of the decoded image source. |

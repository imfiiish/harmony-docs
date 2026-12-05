---
title: "Image_Region"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule-image-region
fileName: capi-image-nativemodule-image-region
lang: en
section: "Guides and API references > API references > Media > Image Kit > C APIs > Structs"
updated: "2026-12-02 11:54:31"
---
# Image_Region

```
struct Image_Region {...}
```

#### Overview

The struct describes the region of an image to decode.

**Since**: 12

**Related module**: [Image_NativeModule](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule)

**Header file**: [image_common.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-common-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| uint32_t x | X coordinate of the region. It cannot be greater than the width of the original image. |
| uint32_t y | Y coordinate of the region. It cannot be greater than the height of the original image. |
| uint32_t width | Width of the output image, in px. |
| uint32_t height | Height of the output image, in px. |

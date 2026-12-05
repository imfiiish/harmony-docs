---
title: "Image_PositionArea"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule-image-positionarea
fileName: capi-image-nativemodule-image-positionarea
lang: en
section: "Guides and API references > API references > Media > Image Kit > C APIs > Structs"
updated: "2026-12-02 11:54:46"
---
# Image_PositionArea

```
typedef struct Image_PositionArea {...} Image_PositionArea
```

#### Overview

The struct describes the area of image pixels to be read from or written to.

**Since**: 22

**Related module**: [Image_NativeModule](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule)

**Header file**: [image_common.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-common-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| uint8_t *pixels | Image pixel data to read or write. For non-YUV pixels, only data in **BGRA_8888** format is supported. |
| size_t pixelsSize | Length of the pixel data, in bytes. |
| uint32_t offset | Offset for reading or writing data, in bytes. |
| uint32_t stride | Stride of the region, that is, the number of bytes occupied by each row of pixels. The value of **stride** must be greater than or equal to the value of **region.size.width** multiplied by 4. |
| [Image_Region](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule-image-region) region | Area for reading or writing. The region's width plus the X coordinate must not exceed the original image's width, and the region's height plus the Y coordinate must not exceed the original image's height. |

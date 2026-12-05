---
title: "OhosPixelMapInfos"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-ohospixelmapinfos
fileName: capi-image-ohospixelmapinfos
lang: en
section: "Guides and API references > API references > Media > Image Kit > C APIs > Structs"
updated: "2026-12-02 11:54:42"
---
# OhosPixelMapInfos

```
typedef struct OhosPixelMapInfos {...} OhosPixelMapInfos
```

#### Overview

This struct describes the basic property information of a PixelMap, including image width and height, memory row size, and pixel format. When calling PixelMap property query APIs, you can use this struct to obtain information such as the width, height, row size, and pixel format of a PixelMap, facilitating unified reading and management of image properties. This struct is applicable to scenarios where PixelMap property information needs to be queried and used.

**Since**: 10

**Related module**: [Image](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image)

**Header file**: [image_pixel_map_mdk.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-pixel-map-mdk-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| uint32_t width | Width of the image, in pixels. |
| uint32_t height | Height of the image, in pixels. |
| uint32_t rowSize | Number of bytes occupied by each row of the image in memory. For DMA memory, it is the image width × bytes per pixel + padding bytes at the end of each row; for other memory types (non-DMA memory), it is the image width × bytes per pixel. The specific memory type depends on how the PixelMap is created. For details, see the description of the PixelMap creation APIs. |
| int32_t pixelFormat | Pixel format of the image. Value range: **0**: unknown format. **2**: RGB_565. **3**: RGBA_8888. **4**: BGRA_8888. **5**: RGB_888. **6**: ALPHA_8. **7**: RGBA_F16. **8**: NV21. **9**: NV12. |

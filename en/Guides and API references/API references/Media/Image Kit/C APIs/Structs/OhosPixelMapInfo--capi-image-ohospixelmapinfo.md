---
title: "OhosPixelMapInfo"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-ohospixelmapinfo
fileName: capi-image-ohospixelmapinfo
lang: en
section: "Guides and API references > API references > Media > Image Kit > C APIs > Structs"
updated: "2026-12-02 11:54:43"
---
# OhosPixelMapInfo

```
struct OhosPixelMapInfo {...}
```

#### Overview

This struct describes the basic property information of a PixelMap, including image width, height, row size, and pixel format. When calling the PixelMap property query API, developers can obtain this information through this struct.

**Since**: 8

**Deprecated from**: 10

**Related module**: [Image](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image)

**Header file**: [image_pixel_map_napi.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-pixel-map-napi-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| uint32_t width | Width of the image, in pixels. |
| uint32_t height | Height of the image, in pixels. |
| uint32_t rowSize | Number of bytes occupied by each row of the image in memory. For DMA memory, it is the image width × bytes per pixel + padding bytes at the end of each row; for other memory types (non-DMA memory), it is the image width × bytes per pixel. The specific memory type depends on how the PixelMap is created. |
| int32_t pixelFormat | Pixel format of the image. Value range: **0**: unknown format. **2**: RGB_565. **3**: RGBA_8888. **4**: BGRA_8888. **5**: RGB_888. **6**: ALPHA_8. **7**: RGBA_F16. **8**: NV21. **9**: NV12. |

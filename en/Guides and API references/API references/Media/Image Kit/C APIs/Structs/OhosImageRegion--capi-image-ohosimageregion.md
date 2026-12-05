---
title: "OhosImageRegion"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-ohosimageregion
fileName: capi-image-ohosimageregion
lang: en
section: "Guides and API references > API references > Media > Image Kit > C APIs > Structs"
updated: "2026-12-02 11:54:43"
---
# OhosImageRegion

```
struct OhosImageRegion {...}
```

#### Overview

The struct describes the region of an image source to decode. It is a member variable of [OhosImageDecodingOps](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-ohosimagedecodingops).

**Since**: 10

**Related module**: [Image](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image)

**Header file**: [image_source_mdk.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-source-mdk-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| int32_t x | X coordinate of the start point, in pixels. |
| int32_t y | Y coordinate of the start point, in pixels. |
| int32_t width | Width of the region, in pixels. |
| int32_t height | Height of the region, in pixels. |

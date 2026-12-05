---
title: "OhosImageComponent"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-ohosimagecomponent
fileName: capi-image-ohosimagecomponent
lang: en
section: "Guides and API references > API references > Media > Image Kit > C APIs > Structs"
updated: "2026-12-02 11:54:41"
---
# OhosImageComponent

```
struct OhosImageComponent {...}
```

#### Overview

The struct describes the information about an image component.

**Since**: 10

**Related module**: [Image](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image)

**Header file**: [image_mdk.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-mdk-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| uint8_t* byteBuffer | Pointer to the buffer that stores the pixel data. |
| size_t size | Size of the pixel data in the memory. |
| int32_t componentType | Type of the pixel data. **1**: OHOS_IMAGE_COMPONENT_FORMAT_YUV_Y, luminance information. **2**: OHOS_IMAGE_COMPONENT_FORMAT_YUV_U, chrominance information. **3**: OHOS_IMAGE_COMPONENT_FORMAT_YUV_V, chrominance difference information. **4**: OHOS_IMAGE_COMPONENT_FORMAT_JPEG, JPEG format. |
| int32_t rowStride | Row stride of the pixel data. Camera preview stream data must be read based on the stride. For details, see [Secondary Processing of Preview Streams (C/C++)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/native-camera-preview-imagereceiver). |
| int32_t pixelStride | Pixel stride of the pixel data. |

---
title: "VideoProcessing_ColorSpaceInfo"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-videoprocessing-videoprocessing-colorspaceinfo
fileName: capi-videoprocessing-videoprocessing-colorspaceinfo
lang: en
section: "Guides and API references > API references > Media > Media Kit > C APIs > Structs"
updated: "2026-12-02 11:54:44"
---
# VideoProcessing_ColorSpaceInfo

```
typedef struct VideoProcessing_ColorSpaceInfo {...} VideoProcessing_ColorSpaceInfo
```

#### Overview

The struct describes the color space information of video processing.

**Reference**: [OH_VideoProcessing_IsColorSpaceConversionSupported](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-video-processing-h#oh_videoprocessing_iscolorspaceconversionsupported)

**Since**: 12

**Related module**: [VideoProcessing](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-videoprocessing)

**Header file**: [video_processing_types.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-video-processing-types-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| int32_t metadataType | Video metadata type. For details, see [OH_NativeBuffer_MetadataType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-buffer-common-h#oh_nativebuffer_metadatatype). |
| int32_t colorSpace | Video color space type. For details, see [OH_NativeBuffer_ColorSpace](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-buffer-common-h#oh_nativebuffer_colorspace). |
| int32_t pixelFormat | Video pixel format. For details, see [OH_NativeBuffer_Format](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-buffer-common-h#oh_nativebuffer_format). |

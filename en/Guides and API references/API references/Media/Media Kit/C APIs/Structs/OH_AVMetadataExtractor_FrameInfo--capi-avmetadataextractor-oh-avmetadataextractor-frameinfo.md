---
title: "OH_AVMetadataExtractor_FrameInfo"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avmetadataextractor-oh-avmetadataextractor-frameinfo
fileName: capi-avmetadataextractor-oh-avmetadataextractor-frameinfo
lang: en
section: "Guides and API references > API references > Media > Media Kit > C APIs > Structs"
updated: "2026-12-02 11:54:46"
---
# OH_AVMetadataExtractor_FrameInfo

```
typedef struct OH_AVMetadataExtractor_FrameInfo {...} OH_AVMetadataExtractor_FrameInfo
```

#### Overview

Defines the information about a frame extracted from a video.

**Since**: 23

**Related module**: [AVMetadataExtractor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avmetadataextractor)

**Header file**: [avmetadata_extractor_base.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avmetadata-extractor-base-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| int64_t requestTimeUs | Time when the user sends the request. |
| int64_t actualTimeUs | Time when the frame is actually extracted. If the extraction fails, the value is **-1**. |
| [OH_PixelmapNative*](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule-oh-pixelmapnative) image | Frame image extracted from the video. If the extraction fails, the value is a null pointer. |
| [OH_AVMetadataExtractor_FetchState](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avmetadata-extractor-base-h#oh_avmetadataextractor_fetchstate) result | Result status of the frame extraction operation. |

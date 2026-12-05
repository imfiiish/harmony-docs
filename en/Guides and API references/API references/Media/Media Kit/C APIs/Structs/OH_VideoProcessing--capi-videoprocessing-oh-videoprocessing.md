---
title: "OH_VideoProcessing"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-videoprocessing-oh-videoprocessing
fileName: capi-videoprocessing-oh-videoprocessing
lang: en
section: "Guides and API references > API references > Media > Media Kit > C APIs > Structs"
updated: "2026-12-02 11:54:44"
---
# OH_VideoProcessing

```
typedef struct OH_VideoProcessing OH_VideoProcessing
```

#### Overview

The struct describes an object for video processing.

You should define a null pointer for **OH_VideoProcessing** and use [OH_VideoProcessing_Create](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-video-processing-h#oh_videoprocessing_create) to create a video processing instance. Before creation, ensure that the pointer is null. You can create different video processing instances with different processing types.

**Since**: 12

**Related module**: [VideoProcessing](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-videoprocessing)

**Header file**: [video_processing_types.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-video-processing-types-h)

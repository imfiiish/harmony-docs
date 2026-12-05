---
title: "VideoProcessing_Callback"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-videoprocessing-videoprocessing-callback
fileName: capi-videoprocessing-videoprocessing-callback
lang: en
section: "Guides and API references > API references > Media > Media Kit > C APIs > Structs"
updated: "2026-12-02 11:54:44"
---
# VideoProcessing_Callback

```
typedef struct VideoProcessing_Callback VideoProcessing_Callback
```

#### Overview

The struct describes a callback object for handling video processing events.

You should define a null pointer for **VideoProcessing_Callback** and use [OH_VideoProcessingCallback_Create](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-video-processing-h#oh_videoprocessingcallback_create) to create a callback object. Before creation, ensure that the pointer is null. After creating the callback object, call [OH_VideoProcessing_RegisterCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-video-processing-h#oh_videoprocessing_registercallback) to register it with the video processing instance.

**Since**: 12

**Related module**: [VideoProcessing](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-videoprocessing)

**Header file**: [video_processing_types.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-video-processing-types-h)

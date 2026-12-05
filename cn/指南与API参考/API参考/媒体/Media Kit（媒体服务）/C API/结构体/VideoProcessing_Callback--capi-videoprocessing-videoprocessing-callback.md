---
title: "VideoProcessing_Callback"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-videoprocessing-videoprocessing-callback
fileName: capi-videoprocessing-videoprocessing-callback
lang: cn
section: "指南与API参考 > API参考 > 媒体 > Media Kit（媒体服务） > C API > 结构体"
updated: "2026-11-30 07:16:28"
---
# VideoProcessing_Callback

```
typedef struct VideoProcessing_Callback VideoProcessing_Callback
```

#### 概述

视频处理回调对象类型。

定义一个VideoProcessing_Callback空指针，调用[OH_VideoProcessingCallback_Create](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-video-processing-h#oh_videoprocessingcallback_create)来创建一个回调对象。创建之前该指针必须为空。通过调用[OH_VideoProcessing_RegisterCallback](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-video-processing-h#oh_videoprocessing_registercallback)来向视频处理实例注册回调对象。

**起始版本：** 12

**相关模块：** [VideoProcessing](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-videoprocessing)

**所在头文件：** [video_processing_types.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-video-processing-types-h)

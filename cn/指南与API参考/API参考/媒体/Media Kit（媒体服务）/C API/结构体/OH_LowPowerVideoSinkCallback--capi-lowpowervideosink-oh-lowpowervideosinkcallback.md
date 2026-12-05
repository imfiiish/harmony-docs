---
title: "OH_LowPowerVideoSinkCallback"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-lowpowervideosink-oh-lowpowervideosinkcallback
fileName: capi-lowpowervideosink-oh-lowpowervideosinkcallback
lang: cn
section: "指南与API参考 > API参考 > 媒体 > Media Kit（媒体服务） > C API > 结构体"
updated: "2026-11-30 07:16:26"
---
# OH_LowPowerVideoSinkCallback

```
typedef struct OH_LowPowerVideoSinkCallback OH_LowPowerVideoSinkCallback;
```

#### 概述

包含了OH_LowPowerVideoSink回调函数指针的集合。

应用需注册此实例结构体到[OH_LowPowerVideoSink](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-lowpowervideosink-oh-lowpowervideosink)实例中，并对回调上报的信息进行处理，保证OH_LowPowerVideoSink的正常运行。

**起始版本：** 20

**相关模块：** [LowPowerVideoSink](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-lowpowervideosink)

**所在头文件：** [lowpower_video_sink_base.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-lowpower-video-sink-base-h)

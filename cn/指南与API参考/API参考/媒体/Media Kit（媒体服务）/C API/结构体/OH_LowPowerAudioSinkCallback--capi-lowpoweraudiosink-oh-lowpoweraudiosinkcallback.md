---
title: "OH_LowPowerAudioSinkCallback"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-lowpoweraudiosink-oh-lowpoweraudiosinkcallback
fileName: capi-lowpoweraudiosink-oh-lowpoweraudiosinkcallback
lang: cn
section: "指南与API参考 > API参考 > 媒体 > Media Kit（媒体服务） > C API > 结构体"
updated: "2026-11-30 07:16:26"
---
# OH_LowPowerAudioSinkCallback

```
typedef struct OH_LowPowerAudioSinkCallback OH_LowPowerAudioSinkCallback;
```

#### 概述

包含了OH_LowPowerAudioSink回调函数指针的集合。

应用需注册此实例结构体到[OH_LowPowerAudioSink](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-lowpoweraudiosink-oh-lowpoweraudiosink)实例中，并对回调上报的信息进行处理，保证OH_LowPowerAudioSink的正常运行。

**起始版本：** 20

**相关模块：** [LowPowerAudioSink](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-lowpoweraudiosink)

**所在头文件：** [lowpower_audio_sink_base.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-lowpower-audio-sink-base-h)

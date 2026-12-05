---
title: "OH_AVScreenCapture"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-avscreencapture-oh-avscreencapture
fileName: capi-avscreencapture-oh-avscreencapture
lang: cn
section: "指南与API参考 > API参考 > 媒体 > Media Kit（媒体服务） > C API > 结构体"
updated: "2026-11-30 07:16:22"
---
# OH_AVScreenCapture

```
typedef struct OH_AVScreenCapture OH_AVScreenCapture
```

#### 概述

通过OH_AVScreenCapture可以获取视频与音频的原始码流。

开发者需通过相关接口创建实例并配置采集参数后进行屏幕录制以获取码流数据。详细的模块设计逻辑与实现机制请参见[AVScreenCapture](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-avscreencapture)。适用于屏幕录制、直播推流等需要捕获屏幕内容及系统/麦克风音频的场景，可帮助应用实现高质量的屏幕采集与音视频数据获取。

**起始版本：** 10

**相关模块：** [AVScreenCapture](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-avscreencapture)

**所在头文件：** [native_avscreen_capture_base.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-native-avscreen-capture-base-h)

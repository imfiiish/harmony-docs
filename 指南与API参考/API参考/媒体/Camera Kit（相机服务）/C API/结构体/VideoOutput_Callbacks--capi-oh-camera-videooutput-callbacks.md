---
title: "VideoOutput_Callbacks"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-camera-videooutput-callbacks
fileName: capi-oh-camera-videooutput-callbacks
lang: cn
section: "指南与API参考 > API参考 > 媒体 > Camera Kit（相机服务） > C API > 结构体"
updated: "2026-11-30 07:16:26"
---
# VideoOutput_Callbacks

```
typedef struct VideoOutput_Callbacks {...} VideoOutput_Callbacks
```

#### 概述

用于录像输出的回调。

**起始版本：** 11

**相关模块：** [OH_Camera](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-camera)

**所在头文件：** [video_output.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-video-output-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| [OH_VideoOutput_OnFrameStart](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-video-output-h#oh_videooutput_onframestart) onFrameStart | 录像输出帧启动事件。 |
| [OH_VideoOutput_OnFrameEnd](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-video-output-h#oh_videooutput_onframeend) onFrameEnd | 录像输出帧结束事件。 |
| [OH_VideoOutput_OnError](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-video-output-h#oh_videooutput_onerror) onError | 录像输出错误事件。 |

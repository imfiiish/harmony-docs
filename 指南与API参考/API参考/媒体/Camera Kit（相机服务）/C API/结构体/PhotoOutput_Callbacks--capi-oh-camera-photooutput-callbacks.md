---
title: "PhotoOutput_Callbacks"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-camera-photooutput-callbacks
fileName: capi-oh-camera-photooutput-callbacks
lang: cn
section: "指南与API参考 > API参考 > 媒体 > Camera Kit（相机服务） > C API > 结构体"
updated: "2026-11-30 07:16:26"
---
# PhotoOutput_Callbacks

```
typedef struct PhotoOutput_Callbacks {...} PhotoOutput_Callbacks
```

#### 概述

拍照输出的回调。

**起始版本：** 11

**相关模块：** [OH_Camera](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-camera)

**所在头文件：** [photo_output.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-photo-output-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| [OH_PhotoOutput_OnFrameStart](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-photo-output-h#oh_photooutput_onframestart) onFrameStart | 拍照输出帧启动事件。 |
| [OH_PhotoOutput_OnFrameShutter](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-photo-output-h#oh_photooutput_onframeshutter) onFrameShutter | 拍照输出帧快门事件。 |
| [OH_PhotoOutput_OnFrameEnd](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-photo-output-h#oh_photooutput_onframeend) onFrameEnd | 拍照输出帧结束事件。 |
| [OH_PhotoOutput_OnError](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-photo-output-h#oh_photooutput_onerror) onError | 拍照输出错误事件。 |

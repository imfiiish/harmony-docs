---
title: "PreviewOutput_Callbacks"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-camera-previewoutput-callbacks
fileName: capi-oh-camera-previewoutput-callbacks
lang: cn
section: "指南与API参考 > API参考 > 媒体 > Camera Kit（相机服务） > C API > 结构体"
updated: "2026-11-30 07:16:26"
---
# PreviewOutput_Callbacks

```
typedef struct PreviewOutput_Callbacks {...} PreviewOutput_Callbacks
```

#### 概述

用于预览输出的回调。

**起始版本：** 11

**相关模块：** [OH_Camera](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-camera)

**所在头文件：** [preview_output.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-preview-output-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| [OH_PreviewOutput_OnFrameStart](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-preview-output-h#oh_previewoutput_onframestart) onFrameStart | 预览输出帧开始事件。 |
| [OH_PreviewOutput_OnFrameEnd](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-preview-output-h#oh_previewoutput_onframeend) onFrameEnd | 预览输出帧结束事件。 |
| [OH_PreviewOutput_OnError](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-preview-output-h#oh_previewoutput_onerror) onError | 预览输出错误事件。 |

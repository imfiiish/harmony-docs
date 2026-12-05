---
title: "CaptureSession_Callbacks"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-camera-capturesession-callbacks
fileName: capi-oh-camera-capturesession-callbacks
lang: cn
section: "指南与API参考 > API参考 > 媒体 > Camera Kit（相机服务） > C API > 结构体"
updated: "2026-11-30 07:16:22"
---
# CaptureSession_Callbacks

```
typedef struct CaptureSession_Callbacks {...} CaptureSession_Callbacks
```

#### 概述

捕获会话的回调。

**起始版本：** 11

**相关模块：** [OH_Camera](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-camera)

**所在头文件：** [capture_session.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-capture-session-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| [OH_CaptureSession_OnFocusStateChange](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-capture-session-h#oh_capturesession_onfocusstatechange) onFocusStateChange | 捕获会话焦点状态更改事件。 |
| [OH_CaptureSession_OnError](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-capture-session-h#oh_capturesession_onerror) onError | 捕获会话错误事件。 |

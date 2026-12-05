---
title: "Camera_FrameShutterInfo"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-camera-camera-frameshutterinfo
fileName: capi-oh-camera-camera-frameshutterinfo
lang: cn
section: "指南与API参考 > API参考 > 媒体 > Camera Kit（相机服务） > C API > 结构体"
updated: "2026-11-30 07:16:10"
---
# Camera_FrameShutterInfo

```
typedef struct Camera_FrameShutterInfo {...} Camera_FrameShutterInfo
```

#### 概述

帧快门回调信息。

**起始版本：** 11

**相关模块：** [OH_Camera](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-camera)

**所在头文件：** [camera.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-camera-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| int32_t captureId | 捕获id。 |
| uint64_t timestamp | 帧的时间戳，单位毫秒。 |

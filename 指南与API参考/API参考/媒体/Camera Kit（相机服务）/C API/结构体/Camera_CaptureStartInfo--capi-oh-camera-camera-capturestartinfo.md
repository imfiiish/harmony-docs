---
title: "Camera_CaptureStartInfo"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-camera-camera-capturestartinfo
fileName: capi-oh-camera-camera-capturestartinfo
lang: cn
section: "指南与API参考 > API参考 > 媒体 > Camera Kit（相机服务） > C API > 结构体"
updated: "2026-11-30 07:16:16"
---
# Camera_CaptureStartInfo

```
typedef struct Camera_CaptureStartInfo {...} Camera_CaptureStartInfo
```

#### 概述

拍照开始信息。

**起始版本：** 12

**相关模块：** [OH_Camera](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-camera)

**所在头文件：** [camera.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-camera-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| int32_t captureId | 拍照id。 |
| int64_t time | 预估的单次拍照底层出sensor采集帧时间，如果上报-1，代表没有预估时间。 |

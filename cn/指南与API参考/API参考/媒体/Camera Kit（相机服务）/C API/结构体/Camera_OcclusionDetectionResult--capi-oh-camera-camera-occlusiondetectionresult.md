---
title: "Camera_OcclusionDetectionResult"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-camera-camera-occlusiondetectionresult
fileName: capi-oh-camera-camera-occlusiondetectionresult
lang: cn
section: "指南与API参考 > API参考 > 媒体 > Camera Kit（相机服务） > C API > 结构体"
updated: "2026-11-30 07:16:27"
---
# Camera_OcclusionDetectionResult

```
typedef struct Camera_OcclusionDetectionResult {...} Camera_OcclusionDetectionResult
```

#### 概述

相机镜头遮挡、脏污检测结果。

**起始版本：** 23

**相关模块：** [OH_Camera](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-camera)

**所在头文件：** [camera.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-camera-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| bool isCameraOccluded | 检查相机镜头是否被遮挡。true表示被遮挡，false表示未被遮挡。 |
| bool isCameraLensDirty | 检查相机镜头是否有脏污。true表示有脏污，false表示没有脏污。 |

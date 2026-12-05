---
title: "Camera_FoldStatusInfo"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-camera-camera-foldstatusinfo
fileName: capi-oh-camera-camera-foldstatusinfo
lang: cn
section: "指南与API参考 > API参考 > 媒体 > Camera Kit（相机服务） > C API > 结构体"
updated: "2026-11-30 07:16:20"
---
# Camera_FoldStatusInfo

```
typedef struct Camera_FoldStatusInfo {...} Camera_FoldStatusInfo
```

#### 概述

折叠状态信息。

**起始版本：** 13

**相关模块：** [OH_Camera](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-camera)

**所在头文件：** [camera.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-camera-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| [Camera_Device](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-camera-camera-device)** supportedCameras | 相机实例列表。 |
| uint32_t cameraSize | 相机列表数量。 |
| [Camera_FoldStatus](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-camera-h#camera_foldstatus) foldStatus | 当前折叠状态。 |

---
title: "Camera_PhotoCaptureSetting"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-camera-camera-photocapturesetting
fileName: capi-oh-camera-camera-photocapturesetting
lang: cn
section: "指南与API参考 > API参考 > 媒体 > Camera Kit（相机服务） > C API > 结构体"
updated: "2026-11-30 07:16:08"
---
# Camera_PhotoCaptureSetting

```
typedef struct Camera_PhotoCaptureSetting {...} Camera_PhotoCaptureSetting
```

#### 概述

要设置的拍照捕获选项。

**起始版本：** 11

**相关模块：** [OH_Camera](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-camera)

**所在头文件：** [camera.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-camera-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| [Camera_QualityLevel](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-camera-h#camera_qualitylevel) quality | 拍照图像质量。 |
| [Camera_ImageRotation](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-camera-h#camera_imagerotation) rotation | 拍照旋转角度。 |
| [Camera_Location](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-camera-camera-location)* location | 拍照位置。 |
| bool mirror | 设置镜像拍照功能开关。 true为打开，false为关闭，默认为false。 |

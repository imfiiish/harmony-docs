---
title: "Camera_Rect"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-camera-camera-rect
fileName: capi-oh-camera-camera-rect
lang: cn
section: "指南与API参考 > API参考 > 媒体 > Camera Kit（相机服务） > C API > 结构体"
updated: "2026-11-30 07:16:12"
---
# Camera_Rect

```
typedef struct Camera_Rect {...} Camera_Rect
```

#### 概述

相机矩形。用于各类检测对象的矩形框绘制。

检测点坐标系以设备横向位置（充电口朝右）为基准。

坐标系原点位于左上角 (0, 0)，右下角对应相机预览流的像素分辨率。

所有参数均为整型像素值，其中topLeftX与topLeftY表示矩形左上角坐标，width与height分别表示矩形的宽高。

**起始版本：** 11

**相关模块：** [OH_Camera](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-camera)

**所在头文件：** [camera.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-camera-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| int32_t topLeftX | 矩形左上角的X坐标。 取值范围：[0, 预览流宽度]，例如对于1920*1440的预览流，取值范围为[0,1920]。 |
| int32_t topLeftY | 矩形左上角的Y坐标。 取值范围：[0, 预览流高度]，例如对于 1920*1440 的预览流，取值范围为[0,1440]。 |
| int32_t width | 矩形宽度。 该值不超过坐标系X轴的上限，即topLeftX的最大值。 |
| int32_t height | 矩形高度。 该值不超过坐标系Y轴的上限，即topLeftY的最大值。 |

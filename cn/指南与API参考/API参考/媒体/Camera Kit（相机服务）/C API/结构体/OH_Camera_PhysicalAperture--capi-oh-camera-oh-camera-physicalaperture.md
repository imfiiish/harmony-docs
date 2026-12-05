---
title: "OH_Camera_PhysicalAperture"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-camera-oh-camera-physicalaperture
fileName: capi-oh-camera-oh-camera-physicalaperture
lang: cn
section: "指南与API参考 > API参考 > 媒体 > Camera Kit（相机服务） > C API > 结构体"
updated: "2026-11-30 07:16:28"
---
# OH_Camera_PhysicalAperture

```
typedef struct OH_Camera_PhysicalAperture {...} OH_Camera_PhysicalAperture
```

#### 概述

物理光圈配置。

**起始版本：** 24

**相关模块：** [OH_Camera](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-camera)

**所在头文件：** [camera.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-camera-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| [OH_Camera_ZoomRange](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-camera-oh-camera-zoomrange) zoomRange | 变焦范围。 |
| float* apertures | 支持的光圈值数组。 |
| size_t apertureCount | 光圈值数量。 |

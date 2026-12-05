---
title: "Camera_MetadataObject"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-camera-camera-metadataobject
fileName: capi-oh-camera-camera-metadataobject
lang: cn
section: "指南与API参考 > API参考 > 媒体 > Camera Kit（相机服务） > C API > 结构体"
updated: "2026-11-30 07:16:14"
---
# Camera_MetadataObject

```
typedef struct Camera_MetadataObject {...} Camera_MetadataObject
```

#### 概述

元数据对象基础。

**起始版本：** 11

**相关模块：** [OH_Camera](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-camera)

**所在头文件：** [camera.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-camera-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| [Camera_MetadataObjectType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-camera-h#camera_metadataobjecttype) type | 元数据对象类型。 |
| int64_t timestamp | 元数据对象时间戳，单位为纳秒（ns）。 |
| [Camera_Rect](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-camera-camera-rect)* boundingBox | 检测到的元数据对象的轴对齐边界框。 |

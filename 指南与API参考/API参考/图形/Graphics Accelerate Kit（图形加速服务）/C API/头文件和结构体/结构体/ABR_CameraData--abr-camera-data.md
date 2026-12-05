---
title: "ABR_CameraData"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/abr-camera-data
fileName: abr-camera-data
lang: cn
section: "指南与API参考 > API参考 > 图形 > Graphics Accelerate Kit（图形加速服务） > C API > 头文件和结构体 > 结构体"
updated: "2026-11-30 07:15:35"
---
# ABR_CameraData

#### 概述

此结构体描述游戏应用每帧的相机运动数据，ABR会结合相机运动数据自适应调整FrameBuffer（帧缓冲，下文简称Buffer）分辨率因子。

**起始版本：** 5.0.0(12)

**相关模块：** [GraphicsAccelerate](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_graphics_accelerate)

**所在头文件：** [abr_base.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/abr-base-8h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| [ABR_Vector3](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/abr-vector3) [rotation](#rotation) | 相机变换的世界空间旋转欧拉角。取值范围：[0, 360]，（单位：deg），参数不在范围内会返回ABR_INVALID_PARAMETER错误码。 |
| [ABR_Vector3](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/abr-vector3) [position](#position) | 相机变换的世界空间位移。 |

#### 结构体成员变量说明

#### position

```
ABR_Vector3 ABR_CameraData::position
```

**描述**

相机变换的世界空间位移。

#### rotation

```
ABR_Vector3 ABR_CameraData::rotation
```

**描述**

相机变换的世界空间旋转欧拉角。取值范围：[0, 360]，（单位：deg），参数不在范围内会返回ABR_INVALID_PARAMETER错误码。

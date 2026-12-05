---
title: "OpenGTX_FrameRenderInfo"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_open_g_t_x___frame_render_info
fileName: _open_g_t_x___frame_render_info
lang: cn
section: "指南与API参考 > API参考 > 图形 > Graphics Accelerate Kit（图形加速服务） > C API > 头文件和结构体 > 结构体"
updated: "2026-11-30 07:15:37"
---
# OpenGTX_FrameRenderInfo

#### 概述

此结构体描述帧渲染信息，游戏应用获取到帧属性后传递此参数。该参数中的相机矩阵通常用于优化渲染层降负载方案的画质效果。

**起始版本：** 5.0.0(12)

**相关模块：** [GraphicsAccelerate](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_graphics_accelerate)

**所在头文件：** [opengtx_base.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/opengtx__base_8h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| [OpenGTX_Vector3](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_open_g_t_x___vector3) [mainCameraPosition](#maincameraposition) | 主摄像头的位置。x、y、z的取值范围均为[-360, 360]，超出取值范围则该值不生效，并且返回[401](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/errorcode-universal#section401-参数检查失败)错误码。单位：deg。 |
| [OpenGTX_Vector3](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_open_g_t_x___vector3) [mainCameraRotate](#maincamerarotate) | 主摄像头的转动，包括偏航、俯仰、侧滚。x、y、z的取值范围均为[-360, 360]，超出取值范围则该值不生效，并且返回[401](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/errorcode-universal#section401-参数检查失败)错误码。单位：deg。 |

#### 结构体成员变量说明

#### mainCameraPosition

```
OpenGTX_Vector3 OpenGTX_FrameRenderInfo::mainCameraPosition
```

**描述**

主摄像头的位置。x、y、z的取值范围均为[-360, 360]，超出取值范围则该值不生效，并且返回[401](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/errorcode-universal#section401-参数检查失败)错误码。单位：deg。

#### mainCameraRotate

```
OpenGTX_Vector3 OpenGTX_FrameRenderInfo::mainCameraRotate
```

**描述**

主摄像头的转动，包括偏航、俯仰、侧滚。x、y、z的取值范围均为[-360, 360]，超出取值范围则该值不生效，并且返回[401](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/errorcode-universal#section401-参数检查失败)错误码。单位：deg。

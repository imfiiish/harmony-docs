---
title: "AREngine_ClipPlaneDistance"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arengine-struct-clipplanedistance
fileName: arengine-struct-clipplanedistance
lang: cn
section: "指南与API参考 > API参考 > 图形 > AR Engine（AR引擎服务） > C API > 头文件和结构体 > 结构体"
updated: "2026-11-30 07:15:37"
---
# AREngine_ClipPlaneDistance

#### 概述

裁剪平面距离数据。

作为[HMS_AREngine_ARCamera_GetProjectionMatrix](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arengine-capi-arengine#hms_arengine_arcamera_getprojectionmatrix)接口输入。

**起始版本：** 5.0.0(12)

**相关模块：** [AR Engine](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arengine-capi-arengine)

**所在头文件：** [ar_engine_core.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arengine-header-file)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| float [near](#near) | OpenGL近裁剪平面距离，单位为米（m）。 |
| float [far](#far) | OpenGL远裁剪平面距离，单位为米（m）。 |

#### 结构体成员变量说明

#### far

```
float AREngine_ClipPlaneDistance::far
```

**描述**

OpenGL远裁剪平面距离，单位为米（m）。

#### near

```
float AREngine_ClipPlaneDistance::near
```

**描述**

OpenGL近裁剪平面距离，单位为米（m）。

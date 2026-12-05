---
title: "HMS_GCP_PickedColorInfo"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/pen-imagefeaturepicker-struct-colorinfo
fileName: pen-imagefeaturepicker-struct-colorinfo
lang: cn
section: "指南与API参考 > API参考 > 系统 > 硬件 > Pen Kit（手写笔服务） > C API > 头文件和结构体 > 结构体"
updated: "2026-11-30 07:26:37"
---
# HMS_GCP_PickedColorInfo

#### 概述

定义取色颜色信息的结构体。

**系统能力：** SystemCapability.Stylus.ColorPicker

**起始版本：** 5.0.0(12)

**相关模块：** [GlobalColorPicker](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/pen-imagefeaturepicker-c)

**所在头文件：** [native_gcp_api.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/pen-headerfile-declare)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| [HMS_GCP_Color](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/pen-imagefeaturepicker-struct-color) color | 提取的颜色值。 |
| [HMS_GCP_ColorSpace](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/pen-imagefeaturepicker-c#hms_gcp_colorspace) colorSpace | 颜色所属的颜色空间。 |
| int64_t [timestamp](#timestamp) | 提取颜色的时间戳，单位为ms。 |

#### 结构体成员变量说明

#### color

```
HMS_GCP_Color HMS_GCP_PickedColorInfo::color
```

**描述**

提取的颜色值。

#### colorSpace

```
HMS_GCP_ColorSpace HMS_GCP_PickedColorInfo::colorSpace
```

**描述**

颜色所属的颜色空间。

#### timestamp

```
int64_t HMS_GCP_PickedColorInfo::timestamp
```

**描述**

提取颜色的时间戳，单位为ms。

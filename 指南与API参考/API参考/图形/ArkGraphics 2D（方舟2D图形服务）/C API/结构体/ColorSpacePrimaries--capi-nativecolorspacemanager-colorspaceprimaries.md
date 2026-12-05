---
title: "ColorSpacePrimaries"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-nativecolorspacemanager-colorspaceprimaries
fileName: capi-nativecolorspacemanager-colorspaceprimaries
lang: cn
section: "指南与API参考 > API参考 > 图形 > ArkGraphics 2D（方舟2D图形服务） > C API > 结构体"
updated: "2026-11-30 07:15:30"
---
# ColorSpacePrimaries

```
typedef struct {...} ColorSpacePrimaries
```

#### 概述

提供色彩原色结构体声明，用于存储色彩空间的红绿蓝三原色和白点的坐标信息。

**起始版本：** 13

**相关模块：** [NativeColorSpaceManager](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-nativecolorspacemanager)

**所在头文件：** [native_color_space_manager.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-native-color-space-manager-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| float rX | 红色的x轴坐标值。 |
| float rY | 红色的y轴坐标值。 |
| float gX | 绿色的x轴坐标值。 |
| float gY | 绿色的y轴坐标值。 |
| float bX | 蓝色的x轴坐标值。 |
| float bY | 蓝色的y轴坐标值。 |
| float wX | 白点的x轴坐标值。 |
| float wY | 白点的y轴坐标值。 |

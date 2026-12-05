---
title: "OH_Drawing_BitmapFormat"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-drawing-oh-drawing-bitmapformat
fileName: capi-drawing-oh-drawing-bitmapformat
lang: cn
section: "指南与API参考 > API参考 > 图形 > ArkGraphics 2D（方舟2D图形服务） > C API > 结构体"
updated: "2026-11-30 07:15:31"
---
# OH_Drawing_BitmapFormat

```
typedef struct {...} OH_Drawing_BitmapFormat
```

#### 概述

结构体用于描述位图像素的格式，包括颜色类型和透明度类型。

**起始版本：** 8

**相关模块：** [Drawing](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-drawing)

**所在头文件：** [drawing_bitmap.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-drawing-bitmap-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| OH_Drawing_ColorFormat colorFormat | 描述位图像素的存储格式。 |
| OH_Drawing_AlphaFormat alphaFormat | 描述位图像素的透明度分量。 |

---
title: "Image_Scale"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-image-nativemodule-image-scale
fileName: capi-image-nativemodule-image-scale
lang: cn
section: "指南与API参考 > API参考 > 媒体 > Image Kit（图片处理服务） > C API > 结构体"
updated: "2026-11-30 07:16:34"
---
# Image_Scale

```
typedef struct Image_Scale {...} Image_Scale
```

#### 概述

图像缩放倍数。

**起始版本：** 22

**相关模块：** [Image_NativeModule](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-image-nativemodule)

**所在头文件：** [image_common.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-image-common-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| float x | 宽度的缩放倍数。 取值不能为0，建议取正数，否则会产生翻转效果。 |
| float y | 高度的缩放倍数。 取值不能为0，建议取正数，否则会产生翻转效果。 |

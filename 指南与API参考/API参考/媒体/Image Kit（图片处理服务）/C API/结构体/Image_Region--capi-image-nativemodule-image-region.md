---
title: "Image_Region"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-image-nativemodule-image-region
fileName: capi-image-nativemodule-image-region
lang: cn
section: "指南与API参考 > API参考 > 媒体 > Image Kit（图片处理服务） > C API > 结构体"
updated: "2026-11-30 07:16:12"
---
# Image_Region

```
struct Image_Region {...}
```

#### 概述

待解码的图像源区域结构体。

**起始版本：** 12

**相关模块：** [Image_NativeModule](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-image-nativemodule)

**所在头文件：** [image_common.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-image-common-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| uint32_t x | 区域横坐标，不能大于原图的宽度。 |
| uint32_t y | 区域纵坐标，不能大于原图的高度。 |
| uint32_t width | 输出图片的宽，单位：像素。 |
| uint32_t height | 输出图片的高，单位：像素。 |

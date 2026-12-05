---
title: "Image_PositionArea"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-image-nativemodule-image-positionarea
fileName: capi-image-nativemodule-image-positionarea
lang: cn
section: "指南与API参考 > API参考 > 媒体 > Image Kit（图片处理服务） > C API > 结构体"
updated: "2026-11-30 07:16:34"
---
# Image_PositionArea

```
typedef struct Image_PositionArea {...} Image_PositionArea
```

#### 概述

要读取或写入的图像像素区域。

**起始版本：** 22

**相关模块：** [Image_NativeModule](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-image-nativemodule)

**所在头文件：** [image_common.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-image-common-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| uint8_t *pixels | 读取或写入的图像像素数据。在非YUV类型像素的情况下仅支持BGRA_8888格式的数据。 |
| size_t pixelsSize | 图像像素数据的长度（单位：字节）。 |
| uint32_t offset | 数据读取或写入的偏移量（单位：字节）。 |
| uint32_t stride | 区域的跨距，即区域中每行像素所占的空间（单位：字节）。stride >= region.size.width * 4。 |
| [Image_Region](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-image-nativemodule-image-region) region | 读取或写入的区域。区域宽度加X坐标不能大于原图的宽度，区域高度加Y坐标不能大于原图的高度。 |

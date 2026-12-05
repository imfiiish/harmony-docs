---
title: "OhosImageSourceOps"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-image-ohosimagesourceops
fileName: capi-image-ohosimagesourceops
lang: cn
section: "指南与API参考 > API参考 > 媒体 > Image Kit（图片处理服务） > C API > 结构体"
updated: "2026-11-30 07:16:27"
---
# OhosImageSourceOps

```
struct OhosImageSourceOps {...}
```

#### 概述

定义图像源选项信息。此选项给[OH_ImageSource_CreateFromUri](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-image-source-mdk-h#oh_imagesource_createfromuri)、[OH_ImageSource_CreateFromFd](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-image-source-mdk-h#oh_imagesource_createfromfd)、[OH_ImageSource_CreateFromData](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-image-source-mdk-h#oh_imagesource_createfromdata)和[OH_ImageSource_CreateIncremental](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-image-source-mdk-h#oh_imagesource_createincremental)接口使用。

**起始版本：** 10

**相关模块：** [Image](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-image)

**所在头文件：** [image_source_mdk.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-image-source-mdk-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| int32_t density | 图像源像素密度。 |
| int32_t pixelFormat | 图像源像素格式，通常用于描述YUV缓冲区。 |
| struct [OhosImageSize](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-image-ohosimagesize) size | 图像源像素宽高的大小。 |

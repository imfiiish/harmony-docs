---
title: "OhosImageSourceInfo"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-image-ohosimagesourceinfo
fileName: capi-image-ohosimagesourceinfo
lang: cn
section: "指南与API参考 > API参考 > 媒体 > Image Kit（图片处理服务） > C API > 结构体"
updated: "2026-11-30 07:16:28"
---
# OhosImageSourceInfo

```
struct OhosImageSourceInfo {...}
```

#### 概述

定义图像源信息，由[OH_ImageSource_GetImageInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-image-source-mdk-h#oh_imagesource_getimageinfo)获取。

**起始版本：** 10

**相关模块：** [Image](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-image)

**所在头文件：** [image_source_mdk.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-image-source-mdk-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| int32_t pixelFormat | 图像源像素格式，由[OH_ImageSource_CreateFromUri](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-image-source-mdk-h#oh_imagesource_createfromuri)、[OH_ImageSource_CreateFromFd](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-image-source-mdk-h#oh_imagesource_createfromfd)和[OH_ImageSource_CreateFromData](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-image-source-mdk-h#oh_imagesource_createfromdata)设置。 |
| int32_t colorSpace | 图像源色彩空间。 |
| int32_t alphaType | 图像源透明度类型。 |
| int32_t density | 图像源密度，由[OH_ImageSource_CreateFromUri](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-image-source-mdk-h#oh_imagesource_createfromuri)、[OH_ImageSource_CreateFromFd](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-image-source-mdk-h#oh_imagesource_createfromfd)和[OH_ImageSource_CreateFromData](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-image-source-mdk-h#oh_imagesource_createfromdata)设置。 |
| struct [OhosImageSize](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-image-ohosimagesize) size | 图像源像素宽高的大小。 |

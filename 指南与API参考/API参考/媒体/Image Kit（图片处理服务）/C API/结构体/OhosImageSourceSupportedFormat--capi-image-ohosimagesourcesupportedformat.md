---
title: "OhosImageSourceSupportedFormat"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-image-ohosimagesourcesupportedformat
fileName: capi-image-ohosimagesourcesupportedformat
lang: cn
section: "指南与API参考 > API参考 > 媒体 > Image Kit（图片处理服务） > C API > 结构体"
updated: "2026-11-30 07:16:29"
---
# OhosImageSourceSupportedFormat

```
struct OhosImageSourceSupportedFormat {...}
```

#### 概述

定义图像源支持的格式字符串。此选项给[OhosImageSourceSupportedFormatList](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-image-ohosimagesourcesupportedformatlist)和[OH_ImageSource_GetSupportedFormats](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-image-source-mdk-h#oh_imagesource_getsupportedformats)接口使用。

**起始版本：** 10

**相关模块：** [Image](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-image)

**所在头文件：** [image_source_mdk.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-image-source-mdk-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| char* format = nullptr | 图像源支持的格式字符串头地址。 |
| size_t size = 0 | 图像源支持的格式字符串大小。 |

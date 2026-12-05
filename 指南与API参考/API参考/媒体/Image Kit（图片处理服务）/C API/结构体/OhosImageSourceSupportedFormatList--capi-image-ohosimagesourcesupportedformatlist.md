---
title: "OhosImageSourceSupportedFormatList"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-image-ohosimagesourcesupportedformatlist
fileName: capi-image-ohosimagesourcesupportedformatlist
lang: cn
section: "指南与API参考 > API参考 > 媒体 > Image Kit（图片处理服务） > C API > 结构体"
updated: "2026-11-30 07:16:29"
---
# OhosImageSourceSupportedFormatList

```
struct OhosImageSourceSupportedFormatList {...}
```

#### 概述

定义图像源支持的格式字符串列表。由[OH_ImageSource_GetSupportedFormats](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-image-source-mdk-h#oh_imagesource_getsupportedformats)获取。

**起始版本：** 10

**相关模块：** [Image](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-image)

**所在头文件：** [image_source_mdk.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-image-source-mdk-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| struct [OhosImageSourceSupportedFormat](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-image-ohosimagesourcesupportedformat)** supportedFormatList = nullptr | 图像源支持的格式字符串列表头地址。 |
| size_t size = 0 | 图像源支持的格式字符串列表大小。 |

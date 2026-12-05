---
title: "OhosImageSourceProperty"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-image-ohosimagesourceproperty
fileName: capi-image-ohosimagesourceproperty
lang: cn
section: "指南与API参考 > API参考 > 媒体 > Image Kit（图片处理服务） > C API > 结构体"
updated: "2026-11-30 07:16:34"
---
# OhosImageSourceProperty

```
struct OhosImageSourceProperty {...}
```

#### 概述

定义图像源属性键值字符串。此选项给[OH_ImageSource_GetImageProperty](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-image-source-mdk-h#oh_imagesource_getimageproperty)和[OH_ImageSource_ModifyImageProperty](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-image-source-mdk-h#oh_imagesource_modifyimageproperty)接口使用。

**起始版本：** 10

**相关模块：** [Image](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-image)

**所在头文件：** [image_source_mdk.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-image-source-mdk-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| char* value = nullptr | 定义图像源属性键值字符串头地址。 |
| size_t size = 0 | 定义图像源属性键值字符串大小。 |

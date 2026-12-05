---
title: "OhosImageSourceDelayTimeList"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-image-ohosimagesourcedelaytimelist
fileName: capi-image-ohosimagesourcedelaytimelist
lang: cn
section: "指南与API参考 > API参考 > 媒体 > Image Kit（图片处理服务） > C API > 结构体"
updated: "2026-11-30 07:16:29"
---
# OhosImageSourceDelayTimeList

```
struct OhosImageSourceDelayTimeList {...}
```

#### 概述

定义图像源延迟时间列表。由[OH_ImageSource_GetDelayTime](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-image-source-mdk-h#oh_imagesource_getdelaytime)获取。

**起始版本：** 10

**相关模块：** [Image](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-image)

**所在头文件：** [image_source_mdk.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-image-source-mdk-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| int32_t* delayTimeList | 图像源延迟时间列表头地址。 |
| size_t size = 0 | 图像源延迟时间列表大小。 |

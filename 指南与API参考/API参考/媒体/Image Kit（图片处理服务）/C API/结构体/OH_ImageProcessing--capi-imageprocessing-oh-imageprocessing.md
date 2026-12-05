---
title: "OH_ImageProcessing"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-imageprocessing-oh-imageprocessing
fileName: capi-imageprocessing-oh-imageprocessing
lang: cn
section: "指南与API参考 > API参考 > 媒体 > Image Kit（图片处理服务） > C API > 结构体"
updated: "2026-11-30 07:16:34"
---
# OH_ImageProcessing

```
typedef struct OH_ImageProcessing OH_ImageProcessing
```

#### 概述

提供OH_ImageProcessing结构体声明。

定义一个初始化为空的OH_ImageProcessing指针，并调用[OH_ImageProcessing_Create](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-image-processing-h#oh_imageprocessing_create)来创建图片处理实例。调用该接口前，应确保传入的指针为空。用户可根据不同的图片处理类型，分别创建多个图片处理实例。

**起始版本：** 13

**相关模块：** [ImageProcessing](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-imageprocessing)

**所在头文件：** [image_processing_types.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-image-processing-types-h)

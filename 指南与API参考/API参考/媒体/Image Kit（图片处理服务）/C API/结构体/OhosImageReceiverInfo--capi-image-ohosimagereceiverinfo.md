---
title: "OhosImageReceiverInfo"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-image-ohosimagereceiverinfo
fileName: capi-image-ohosimagereceiverinfo
lang: cn
section: "指南与API参考 > API参考 > 媒体 > Image Kit（图片处理服务） > C API > 结构体"
updated: "2026-11-30 07:16:26"
---
# OhosImageReceiverInfo

```
struct OhosImageReceiverInfo {...}
```

#### 概述

定义ImageReceiver的相关信息。

**起始版本：** 10

**相关模块：** [Image](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-image)

**所在头文件：** [image_receiver_mdk.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-image-receiver-mdk-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| int32_t width | 消费端接收图片时的默认图像宽度，用pixels表示。 |
| int32_t height | 消费端接收图片时的默认图像高度，用pixels表示。 |
| int32_t format | 通过接收器创建图像格式OHOS_IMAGE_FORMAT_JPEG。 |
| int32_t capicity | 图片缓存数量的最大值。该参数仅作为期望值，实际capacity由设备硬件决定。 |

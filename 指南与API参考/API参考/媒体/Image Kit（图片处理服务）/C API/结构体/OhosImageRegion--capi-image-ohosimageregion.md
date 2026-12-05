---
title: "OhosImageRegion"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-image-ohosimageregion
fileName: capi-image-ohosimageregion
lang: cn
section: "指南与API参考 > API参考 > 媒体 > Image Kit（图片处理服务） > C API > 结构体"
updated: "2026-11-30 07:16:26"
---
# OhosImageRegion

```
struct OhosImageRegion {...}
```

#### 概述

定义图像源解码的范围选项。是[OhosImageDecodingOps](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-image-ohosimagedecodingops)的成员变量。

**起始版本：** 10

**相关模块：** [Image](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-image)

**所在头文件：** [image_source_mdk.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-image-source-mdk-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| int32_t x | 起始x坐标，用pixels表示。 |
| int32_t y | 起始y坐标，用pixels表示。 |
| int32_t width | 宽度范围，用pixels表示。 |
| int32_t height | 高度范围，用pixels表示。 |

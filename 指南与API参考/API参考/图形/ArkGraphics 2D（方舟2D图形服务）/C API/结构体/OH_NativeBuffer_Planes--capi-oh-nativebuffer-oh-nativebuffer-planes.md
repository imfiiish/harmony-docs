---
title: "OH_NativeBuffer_Planes"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-nativebuffer-oh-nativebuffer-planes
fileName: capi-oh-nativebuffer-oh-nativebuffer-planes
lang: cn
section: "指南与API参考 > API参考 > 图形 > ArkGraphics 2D（方舟2D图形服务） > C API > 结构体"
updated: "2026-11-30 07:15:30"
---
# OH_NativeBuffer_Planes

```
typedef struct {...} OH_NativeBuffer_Planes
```

#### 概述

OH_NativeBuffer的图像平面格式信息。

**起始版本：** 12

**相关模块：** [OH_NativeBuffer](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-nativebuffer)

**所在头文件：** [native_buffer.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-native-buffer-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| uint32_t planeCount | 不同平面的数量。 |
| [OH_NativeBuffer_Plane](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-nativebuffer-oh-nativebuffer-plane) planes[4] | 图像平面格式信息数组。 |

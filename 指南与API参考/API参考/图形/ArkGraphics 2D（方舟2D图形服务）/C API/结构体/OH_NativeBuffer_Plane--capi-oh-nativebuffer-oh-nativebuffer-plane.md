---
title: "OH_NativeBuffer_Plane"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-nativebuffer-oh-nativebuffer-plane
fileName: capi-oh-nativebuffer-oh-nativebuffer-plane
lang: cn
section: "指南与API参考 > API参考 > 图形 > ArkGraphics 2D（方舟2D图形服务） > C API > 结构体"
updated: "2026-11-30 07:15:30"
---
# OH_NativeBuffer_Plane

```
typedef struct {...} OH_NativeBuffer_Plane
```

#### 概述

单个图像平面格式信息。

**起始版本：** 12

**相关模块：** [OH_NativeBuffer](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-nativebuffer)

**所在头文件：** [native_buffer.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-native-buffer-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| uint64_t offset | 图像平面的偏移量，单位为Byte。 |
| uint32_t rowStride | 从图像一行的第一个值到下一行的第一个值的距离，单位为Byte。 |
| uint32_t columnStride | 从图像一列的第一个值到下一列的第一个值的距离，单位为Byte。 |

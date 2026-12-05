---
title: "OH_NativeVSync_ExpectedRateRange"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-nativevsync-oh-nativevsync-expectedraterange
fileName: capi-nativevsync-oh-nativevsync-expectedraterange
lang: cn
section: "指南与API参考 > API参考 > 图形 > ArkGraphics 2D（方舟2D图形服务） > C API > 结构体"
updated: "2026-11-30 07:15:34"
---
# OH_NativeVSync_ExpectedRateRange

```
typedef struct {...} OH_NativeVSync_ExpectedRateRange
```

#### 概述

期望帧率范围结构体。

**起始版本：** 20

**相关模块：** [NativeVsync](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-nativevsync)

**所在头文件：** [native_vsync.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-native-vsync-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| int32_t min | 帧率范围的最小帧率。 |
| int32_t max | 帧率范围的最大帧率。 |
| int32_t expected | 帧率范围的期望帧率。 |

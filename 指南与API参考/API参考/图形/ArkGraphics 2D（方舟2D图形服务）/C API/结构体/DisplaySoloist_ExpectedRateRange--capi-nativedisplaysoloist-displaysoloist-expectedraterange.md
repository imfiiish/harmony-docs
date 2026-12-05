---
title: "DisplaySoloist_ExpectedRateRange"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-nativedisplaysoloist-displaysoloist-expectedraterange
fileName: capi-nativedisplaysoloist-displaysoloist-expectedraterange
lang: cn
section: "指南与API参考 > API参考 > 图形 > ArkGraphics 2D（方舟2D图形服务） > C API > 结构体"
updated: "2026-11-30 07:15:31"
---
# DisplaySoloist_ExpectedRateRange

```
typedef struct {...} DisplaySoloist_ExpectedRateRange
```

#### 概述

期望帧率范围结构体，用于设置DisplaySoloist（可变帧率独立线程绘制）的期望帧率范围。设置的期望帧率范围将作为系统调度的参考，系统会尽量在此范围内调整绘制帧率。

**起始版本：** 12

**相关模块：** [NativeDisplaySoloist](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-nativedisplaysoloist)

**所在头文件：** [native_display_soloist.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-native-display-soloist-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| int32_t min | 期望的最小帧率，单位为帧/秒（fps），取值范围为[0, 设备支持的最大刷新率]。 |
| int32_t max | 期望的最大帧率，单位为帧/秒（fps），取值范围为[min, 设备支持的最大刷新率]。 |
| int32_t expected | 期望的目标帧率，单位为帧/秒（fps），取值范围为[min, max]。 |

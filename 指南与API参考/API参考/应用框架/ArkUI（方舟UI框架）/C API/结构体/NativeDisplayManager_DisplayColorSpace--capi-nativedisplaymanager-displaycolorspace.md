---
title: "NativeDisplayManager_DisplayColorSpace"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-nativedisplaymanager-displaycolorspace
fileName: capi-nativedisplaymanager-displaycolorspace
lang: cn
section: "指南与API参考 > API参考 > 应用框架 > ArkUI（方舟UI框架） > C API > 结构体"
updated: "2026-11-30 07:22:41"
---
# NativeDisplayManager_DisplayColorSpace

```
typedef struct {...} NativeDisplayManager_DisplayColorSpace
```

#### 概述

显示设备支持的色域类型信息。

**起始版本：** 14

**相关模块：** [OH_DisplayManager](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-displaymanager)

**所在头文件：** [oh_display_info.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-display-info-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| uint32_t colorSpaceLength | 显示设备支持的色域类型数量。 |
| uint32_t* colorSpaces | 指向显示设备支持的色域类型数组的指针。 |

---
title: "Print_Resolution"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-print-print-resolution
fileName: capi-oh-print-print-resolution
lang: cn
section: "指南与API参考 > API参考 > 系统 > 基础功能 > Basic Services Kit（基础服务） > C API > 结构体"
updated: "2026-11-30 07:26:36"
---
# Print_Resolution

```
typedef struct {...} Print_Resolution
```

#### 概述

Print_Resolution用于表示以dpi为单位的打印分辨率，可控制打印输出的精细度与质量。

**起始版本：** 12

**相关模块：** [OH_Print](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-print)

**所在头文件：** [ohprint.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-ohprint-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| uint32_t horizontalDpi | 水平方向的打印分辨率，单位为dpi。 |
| uint32_t verticalDpi | 垂直方向的打印分辨率，单位为dpi。 |

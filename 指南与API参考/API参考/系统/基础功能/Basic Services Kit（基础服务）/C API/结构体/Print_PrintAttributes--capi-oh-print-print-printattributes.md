---
title: "Print_PrintAttributes"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-print-print-printattributes
fileName: capi-oh-print-print-printattributes
lang: cn
section: "指南与API参考 > API参考 > 系统 > 基础功能 > Basic Services Kit（基础服务） > C API > 结构体"
updated: "2026-11-30 07:26:36"
---
# Print_PrintAttributes

```
typedef struct {...} Print_PrintAttributes
```

#### 概述

表示打印属性结构体，用于配置打印任务的各项属性（如打印范围、纸张尺寸、边距、份数、双面模式、色彩模式、打印方向及打印选项等），适用于需要对打印输出进行精细化控制的场景。

**起始版本：** 13

**相关模块：** [OH_Print](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-print)

**所在头文件：** [ohprint.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-ohprint-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| [Print_Range](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-print-print-range) pageRange | 打印范围。 |
| [Print_PageSize](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-print-print-pagesize) pageSize | 打印纸张尺寸。 |
| [Print_Margin](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-print-print-margin) pageMargin | 打印边距。 |
| uint32_t copyNumber | 份数。取值范围：大于等于1。 |
| uint32_t duplexMode | 双面模式。有效取值参见[Print_DuplexMode](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-ohprint-h#print_duplexmode)枚举定义。 |
| uint32_t colorMode | 色彩模式。有效取值参见[Print_ColorMode](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-ohprint-h#print_colormode)枚举定义。 |
| bool isSequential | 顺序打印。 true表示顺序打印，false表示逆序打印。 |
| bool isLandscape | 打印方向（是否横向）。 true表示打印方向为横向，false表示打印方向为纵向。 |
| bool hasOption | 打印选项标志。 true表示有打印选项（options字段有效），false表示没有打印选项（options字段无效）。 |
| char options[256] | 打印选项，用于传递额外的打印配置参数。仅在hasOption为true时生效，最大长度255个字符。 |

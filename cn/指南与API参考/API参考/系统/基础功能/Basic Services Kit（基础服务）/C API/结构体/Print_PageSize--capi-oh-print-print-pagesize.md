---
title: "Print_PageSize"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-print-print-pagesize
fileName: capi-oh-print-print-pagesize
lang: cn
section: "指南与API参考 > API参考 > 系统 > 基础功能 > Basic Services Kit（基础服务） > C API > 结构体"
updated: "2026-11-30 07:26:35"
---
# Print_PageSize

```
typedef struct {...} Print_PageSize
```

#### 概述

Print_PageSize用于表示打印任务中的纸张尺寸信息，包含纸张ID、名称、宽度与高度等关键属性，适用于需要在打印配置流程中指定或查询纸张规格的场景。

**起始版本：** 12

**相关模块：** [OH_Print](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-print)

**所在头文件：** [ohprint.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-ohprint-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| char *id | 纸张尺寸的唯一标识ID，用于区分不同标准纸张规格。 |
| char *name | 纸张尺寸的名称，如"A4"、"Letter"等标准纸张规格。 |
| uint32_t width | 纸张宽度，单位：密尔（千分之一英寸）。取值原则：大于0。 |
| uint32_t height | 纸张高度，单位：密尔（千分之一英寸）。取值原则：大于0。 |

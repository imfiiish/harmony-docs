---
title: "Asset_Value"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-assettype-asset-value
fileName: capi-assettype-asset-value
lang: cn
section: "指南与API参考 > API参考 > 系统 > 安全 > Asset Store Kit（关键资产存储服务） > C API > 结构体"
updated: "2026-11-30 07:26:10"
---
# Asset_Value

```
typedef union {...} Asset_Value
```

#### 概述

关键资产属性的值（内容）。

**起始版本：** 11

**相关模块：** [AssetType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-assettype)

**所在头文件：** [asset_type.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-asset-type-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| bool boolean | 该字段用于传入bool类型的属性值。 |
| uint32_t u32 | 该字段用于传入uint32类型的属性值。 |
| [Asset_Blob](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-assettype-asset-blob) blob | 该字段用于传入bytes类型的属性值。 |

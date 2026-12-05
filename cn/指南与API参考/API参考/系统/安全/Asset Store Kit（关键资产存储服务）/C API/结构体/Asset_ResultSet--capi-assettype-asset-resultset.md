---
title: "Asset_ResultSet"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-assettype-asset-resultset
fileName: capi-assettype-asset-resultset
lang: cn
section: "指南与API参考 > API参考 > 系统 > 安全 > Asset Store Kit（关键资产存储服务） > C API > 结构体"
updated: "2026-11-30 07:26:20"
---
# Asset_ResultSet

```
typedef struct {...} Asset_ResultSet
```

#### 概述

多条关键资产的查询结果。

**起始版本：** 11

**相关模块：** [AssetType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-assettype)

**所在头文件：** [asset_type.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-asset-type-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| uint32_t count | 关键资产的条数。 |
| [Asset_Result](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-assettype-asset-result) *results | 指向关键资产数组的指针。 |

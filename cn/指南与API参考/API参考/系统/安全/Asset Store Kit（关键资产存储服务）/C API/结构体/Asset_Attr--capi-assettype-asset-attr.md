---
title: "Asset_Attr"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-assettype-asset-attr
fileName: capi-assettype-asset-attr
lang: cn
section: "指南与API参考 > API参考 > 系统 > 安全 > Asset Store Kit（关键资产存储服务） > C API > 结构体"
updated: "2026-11-30 07:26:13"
---
# Asset_Attr

```
typedef struct {...} Asset_Attr
```

#### 概述

关键资产属性，属性由标签和值组成，以键值对的形式存在。

**起始版本：** 11

**相关模块：** [AssetType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-assettype)

**所在头文件：** [asset_type.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-asset-type-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| uint32_t tag | 关键资产属性的标签。 |
| [Asset_Value](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-assettype-asset-value) value | 关键资产属性的值（内容）。 |

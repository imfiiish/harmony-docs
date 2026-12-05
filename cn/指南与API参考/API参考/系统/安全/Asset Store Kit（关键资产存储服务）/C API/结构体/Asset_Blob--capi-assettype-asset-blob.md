---
title: "Asset_Blob"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-assettype-asset-blob
fileName: capi-assettype-asset-blob
lang: cn
section: "指南与API参考 > API参考 > 系统 > 安全 > Asset Store Kit（关键资产存储服务） > C API > 结构体"
updated: "2026-11-30 07:25:56"
---
# Asset_Blob

```
typedef struct {...} Asset_Blob
```

#### 概述

二进制数组类型，即不定长的字节数组。

**起始版本：** 11

**相关模块：** [AssetType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-assettype)

**所在头文件：** [asset_type.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-asset-type-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| uint32_t size | 表示字节数组的大小。 |
| uint8_t *data | 指向字节数组的指针。 |

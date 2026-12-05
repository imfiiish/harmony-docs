---
title: "Asset_SyncResult"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-assettype-asset-syncresult
fileName: capi-assettype-asset-syncresult
lang: cn
section: "指南与API参考 > API参考 > 系统 > 安全 > Asset Store Kit（关键资产存储服务） > C API > 结构体"
updated: "2026-11-30 07:26:22"
---
# Asset_SyncResult

```
typedef struct {...} Asset_SyncResult
```

#### 概述

关键资产同步结果。

**起始版本：** 20

**相关模块：** [AssetType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-assettype)

**所在头文件：** [asset_type.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-asset-type-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| int32_t resultCode | 关键资产同步的结果码。同步成功时结果码为0，同步失败时结果码参考[Asset_ResultCode](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-asset-type-h#asset_resultcode)。 |
| uint32_t totalCount | 触发同步的关键资产总数。 |
| uint32_t failedCount | 关键资产同步失败的数量。 |

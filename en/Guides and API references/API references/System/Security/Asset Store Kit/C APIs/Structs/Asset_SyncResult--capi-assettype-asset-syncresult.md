---
title: "Asset_SyncResult"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-assettype-asset-syncresult
fileName: capi-assettype-asset-syncresult
lang: en
section: "Guides and API references > API references > System > Security > Asset Store Kit > C APIs > Structs"
updated: "2026-12-02 12:02:28"
---
# Asset_SyncResult

```
typedef struct {...} Asset_SyncResult
```

#### Overview

Represents the sync result of an asset.

**Since**: 20

**Related module**: [AssetType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-assettype)

**Header file:** [asset_type.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-asset-type-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| int32_t resultCode | Result code of the critical asset synchronization. The result code is 0 when synchronization succeeds, and when synchronization fails, refer to [Asset_ResultCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-asset-type-h#asset_resultcode) for the result code. |
| uint32_t totalCount | Total number of assets to be synced. |
| uint32_t failedCount | Number of assets that fail to be synced. |

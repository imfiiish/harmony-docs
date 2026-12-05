---
title: "Asset_ResultSet"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-assettype-asset-resultset
fileName: capi-assettype-asset-resultset
lang: en
section: "Guides and API references > API references > System > Security > Asset Store Kit > C APIs > Structs"
updated: "2026-12-02 12:02:27"
---
# Asset_ResultSet

```
typedef struct {...} Asset_ResultSet
```

#### Overview

Query result of multiple critical assets.

**Since**: 11

**Related module**: [AssetType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-assettype)

**Header file:** [asset_type.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-asset-type-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| uint32_t count | Number of assets in the query result. |
| [Asset_Result](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-assettype-asset-result) *results | Pointer to the array of assets. |

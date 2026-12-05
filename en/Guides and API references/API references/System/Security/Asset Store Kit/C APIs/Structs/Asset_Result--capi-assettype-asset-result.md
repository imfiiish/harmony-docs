---
title: "Asset_Result"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-assettype-asset-result
fileName: capi-assettype-asset-result
lang: en
section: "Guides and API references > API references > System > Security > Asset Store Kit > C APIs > Structs"
updated: "2026-12-02 12:02:24"
---
# Asset_Result

```
typedef struct {...} Asset_Result
```

#### Overview

Query result of a single critical asset.

**Since**: 11

**Related module**: [AssetType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-assettype)

**Header file:** [asset_type.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-asset-type-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| uint32_t count | Number of asset attributes in the query result. |
| [Asset_Attr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-assettype-asset-attr) *attrs | Pointer to the array of the asset attributes. |

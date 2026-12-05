---
title: "Asset_Value"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-assettype-asset-value
fileName: capi-assettype-asset-value
lang: en
section: "Guides and API references > API references > System > Security > Asset Store Kit > C APIs > Structs"
updated: "2026-12-02 12:02:18"
---
# Asset_Value

```
typedef union {...} Asset_Value
```

#### Overview

The value (content) of a key asset attribute.

**Since**: 11

**Related module**: [AssetType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-assettype)

**Header file:** [asset_type.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-asset-type-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| bool boolean | This field is used to pass a bool-type attribute value. |
| uint32_t u32 | This field is used to pass a uint32-type attribute value. |
| [Asset_Blob](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-assettype-asset-blob) blob | This field is used to pass a bytes-type attribute value. |

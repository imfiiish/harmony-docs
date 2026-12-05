---
title: "Asset_Blob"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-assettype-asset-blob
fileName: capi-assettype-asset-blob
lang: en
section: "Guides and API references > API references > System > Security > Asset Store Kit > C APIs > Structs"
updated: "2026-12-02 12:02:06"
---
# Asset_Blob

```
typedef struct {...} Asset_Blob
```

#### Overview

Defines a binary array, that is, an array of bytes with variable length.

**Since**: 11

**Related module**: [AssetType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-assettype)

**Header file:** [asset_type.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-asset-type-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| uint32_t size | Size of the byte array. |
| uint8_t *data | Pointer to the byte array. |

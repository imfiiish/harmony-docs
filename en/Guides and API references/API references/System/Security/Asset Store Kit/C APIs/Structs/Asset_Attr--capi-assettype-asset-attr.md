---
title: "Asset_Attr"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-assettype-asset-attr
fileName: capi-assettype-asset-attr
lang: en
section: "Guides and API references > API references > System > Security > Asset Store Kit > C APIs > Structs"
updated: "2026-12-02 12:02:20"
---
# Asset_Attr

```
typedef struct {...} Asset_Attr
```

#### Overview

Critical asset attribute. An attribute consists of a tag and a value, and exists in the form of a key-value pair.

**Since**: 11

**Related module**: [AssetType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-assettype)

**Header file:** [asset_type.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-asset-type-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| uint32_t tag | Tag of the critical asset attribute. |
| [Asset_Value](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-assettype-asset-value) value | The value (content) of a key asset attribute. |

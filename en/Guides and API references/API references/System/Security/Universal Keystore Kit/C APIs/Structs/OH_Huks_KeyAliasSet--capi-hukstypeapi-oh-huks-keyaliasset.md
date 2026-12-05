---
title: "OH_Huks_KeyAliasSet"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hukstypeapi-oh-huks-keyaliasset
fileName: capi-hukstypeapi-oh-huks-keyaliasset
lang: en
section: "Guides and API references > API references > System > Security > Universal Keystore Kit > C APIs > Structs"
updated: "2026-12-02 12:02:41"
---
# OH_Huks_KeyAliasSet

```
struct OH_Huks_KeyAliasSet {...}
```

#### Overview

Defines the struct of a key alias set.

**Since**: 20

**Related module**: [HuksTypeApi](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hukstypeapi)

**Header file**: [native_huks_type.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-huks-type-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| uint32_t aliasesCnt | Number of key aliases. |
| struct [OH_Huks_Blob](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hukstypeapi-oh-huks-blob) *aliases | Pointer to the key alias set. |

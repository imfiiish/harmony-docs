---
title: "OH_Huks_KeyMaterialRsa"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hukstypeapi-oh-huks-keymaterialrsa
fileName: capi-hukstypeapi-oh-huks-keymaterialrsa
lang: en
section: "Guides and API references > API references > System > Security > Universal Keystore Kit > C APIs > Structs"
updated: "2026-12-02 12:02:40"
---
# OH_Huks_KeyMaterialRsa

```
struct OH_Huks_KeyMaterialRsa {...}
```

#### Overview

Defines the struct for an RSA key.

**Since**: 9

**Related module:** [HuksTypeApi](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hukstypeapi)

**Header file**: [native_huks_type.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-huks-type-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| enum [OH_Huks_KeyAlg](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-huks-type-h#oh_huks_keyalg) keyAlg | Algorithm of the key. |
| uint32_t keySize | Length of the key, in bits. |
| uint32_t nSize | Length of n, in bytes. |
| uint32_t eSize | Length of e, in bytes. |
| uint32_t dSize | Length of d, in bytes. |

---
title: "OH_Huks_KeyMaterialDh"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hukstypeapi-oh-huks-keymaterialdh
fileName: capi-hukstypeapi-oh-huks-keymaterialdh
lang: en
section: "Guides and API references > API references > System > Security > Universal Keystore Kit > C APIs > Structs"
updated: "2026-12-02 12:02:41"
---
# OH_Huks_KeyMaterialDh

```
struct OH_Huks_KeyMaterialDh {...}
```

#### Overview

Defines the struct for a DH key.

**Since**: 9

**Related module**: [HuksTypeApi](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hukstypeapi)

**Header file**: [native_huks_type.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-huks-type-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| enum [OH_Huks_KeyAlg](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-huks-type-h#oh_huks_keyalg) keyAlg | Algorithm of the key. |
| uint32_t keySize | Length of the DH key, in bits. |
| uint32_t pubKeySize | Length of the public key, in bytes. |
| uint32_t priKeySize | Length of the private key, in bytes. |
| uint32_t reserved | Reserved field. |

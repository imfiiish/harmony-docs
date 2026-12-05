---
title: "OH_Huks_KeyMaterial25519"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hukstypeapi-oh-huks-keymaterial25519
fileName: capi-hukstypeapi-oh-huks-keymaterial25519
lang: en
section: "Guides and API references > API references > System > Security > Universal Keystore Kit > C APIs > Structs"
updated: "2026-12-02 12:02:41"
---
# OH_Huks_KeyMaterial25519

```
struct OH_Huks_KeyMaterial25519 {...}
```

#### Overview

Defines a struct of a 25519 key.

**Since**: 9

**Related module**: [HuksTypeApi](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hukstypeapi)

**Header file**: [native_huks_type.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-huks-type-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| enum [OH_Huks_KeyAlg](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-huks-type-h#oh_huks_keyalg) keyAlg | Algorithm of the key. |
| uint32_t keySize | Length of the 25519 key, in bits. |
| uint32_t pubKeySize | Length of the public key, in bytes. |
| uint32_t priKeySize | Length of the private key, in bytes. |
| uint32_t reserved | The reserved field. You are advised to set the value to **0**. |

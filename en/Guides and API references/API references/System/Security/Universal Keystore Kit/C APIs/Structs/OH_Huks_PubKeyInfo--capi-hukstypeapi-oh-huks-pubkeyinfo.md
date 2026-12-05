---
title: "OH_Huks_PubKeyInfo"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hukstypeapi-oh-huks-pubkeyinfo
fileName: capi-hukstypeapi-oh-huks-pubkeyinfo
lang: en
section: "Guides and API references > API references > System > Security > Universal Keystore Kit > C APIs > Structs"
updated: "2026-12-02 12:02:38"
---
# OH_Huks_PubKeyInfo

```
struct OH_Huks_PubKeyInfo {...}
```

#### Overview

Defines the struct of a public key.

**Since**: 9

**Related module**: [HuksTypeApi](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hukstypeapi)

**Header file**: [native_huks_type.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-huks-type-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| enum [OH_Huks_KeyAlg](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-huks-type-h#oh_huks_keyalg) keyAlg | Algorithm of the public key. |
| uint32_t keySize | Length of the public key, in bits. |
| uint32_t nOrXSize | Length of the n or X value, in bytes. |
| uint32_t eOrYSize | Length of the e or Y value, in bytes. |
| uint32_t placeHolder | Size of the placeholder, in bytes. |

---
title: "OH_Huks_KeyMaterialEcc"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hukstypeapi-oh-huks-keymaterialecc
fileName: capi-hukstypeapi-oh-huks-keymaterialecc
lang: en
section: "Guides and API references > API references > System > Security > Universal Keystore Kit > C APIs > Structs"
updated: "2026-12-02 12:02:41"
---
# OH_Huks_KeyMaterialEcc

```
struct OH_Huks_KeyMaterialEcc {...}
```

#### Overview

Defines the struct for an ECC key.

**Since**: 9

**Related module:** [HuksTypeApi](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hukstypeapi)

**Header file**: [native_huks_type.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-huks-type-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| enum [OH_Huks_KeyAlg](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-huks-type-h#oh_huks_keyalg) keyAlg | Algorithm of the key. |
| uint32_t keySize | Length of the key, in bits. |
| uint32_t xSize | Length of the x value, in bytes. |
| uint32_t ySize | Length of the y value, in bytes. |
| uint32_t zSize | Length of the z value, in bytes. |

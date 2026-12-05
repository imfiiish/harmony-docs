---
title: "OH_Huks_ExternalCryptoParamSet"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-huksexternalcryptotypeapi-oh-huks-externalcryptoparamset
fileName: capi-huksexternalcryptotypeapi-oh-huks-externalcryptoparamset
lang: en
section: "Guides and API references > API references > System > Security > Universal Keystore Kit > C APIs > Structs"
updated: "2026-12-02 12:02:18"
---
# OH_Huks_ExternalCryptoParamSet

```
typedef struct OH_Huks_ExternalCryptoParamSet {...} OH_Huks_ExternalCryptoParamSet
```

#### Overview

Defines the struct of the external crypto parameter set.

**Since**: 22

**Related module**: [HuksExternalCryptoTypeApi](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-huksexternalcryptotypeapi)

**Header file**: [native_huks_external_crypto_type.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-huks-external-crypto-type-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| uint32_t paramSetSize | Memory size occupied by the parameter set, in bytes. **Since:** 22 |
| uint32_t paramsCnt | Number of parameters in the parameter set. **Since**: 22 |
| [OH_Huks_ExternalCryptoParam](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-huksexternalcryptotypeapi-oh-huks-externalcryptoparam) params[] | Parameter array. The size is determined by **paramSetSize** and **paramsCnt**. **Since**: 22 |

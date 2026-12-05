---
title: "OH_Huks_ExternalCryptoParam"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-huksexternalcryptotypeapi-oh-huks-externalcryptoparam
fileName: capi-huksexternalcryptotypeapi-oh-huks-externalcryptoparam
lang: en
section: "Guides and API references > API references > System > Security > Universal Keystore Kit > C APIs > Structs"
updated: "2026-12-02 12:02:06"
---
# OH_Huks_ExternalCryptoParam

```
typedef struct {...} OH_Huks_ExternalCryptoParam
```

#### Overview

Defines a single parameter in a parameter set.

**Since**: 22

**Related modules**: [HuksExternalCryptoTypeApi](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-huksexternalcryptotypeapi)

**Header file**: [native_huks_external_crypto_type.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-huks-external-crypto-type-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| uint32_t tag | Tag value. |
| union { bool boolParam; int32_t int32Param; uint32_t uint32Param; uint64_t uint64Param; [struct OH_Huks_Blob](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hukstypeapi-oh-huks-blob) blob; } | Tag content. **boolParam**: Boolean-type parameter. **int32Param**: int32_t-type parameter. **uint32Param**: uint32_t-type parameter. **uint64Param**: uint64_t-type parameter. **blob**: OH_Huks_Blob-type parameter. |

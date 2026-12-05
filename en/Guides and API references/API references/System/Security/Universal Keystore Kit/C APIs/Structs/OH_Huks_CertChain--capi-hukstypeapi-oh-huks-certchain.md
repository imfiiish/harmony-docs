---
title: "OH_Huks_CertChain"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hukstypeapi-oh-huks-certchain
fileName: capi-hukstypeapi-oh-huks-certchain
lang: en
section: "Guides and API references > API references > System > Security > Universal Keystore Kit > C APIs > Structs"
updated: "2026-12-02 12:02:32"
---
# OH_Huks_CertChain

```
struct OH_Huks_CertChain {...}
```

#### Overview

Defines the struct of a certificate chain.

**Since**: 9

**Related module:** [HuksTypeApi](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hukstypeapi)

**Header file**: [native_huks_type.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-huks-type-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| struct [OH_Huks_Blob](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hukstypeapi-oh-huks-blob) *certs | Pointer to the certificate data. |
| uint32_t certsCount | Number of certificates. |

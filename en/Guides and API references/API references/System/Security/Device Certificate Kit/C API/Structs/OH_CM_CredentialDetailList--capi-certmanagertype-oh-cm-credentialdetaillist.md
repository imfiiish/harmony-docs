---
title: "OH_CM_CredentialDetailList"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-certmanagertype-oh-cm-credentialdetaillist
fileName: capi-certmanagertype-oh-cm-credentialdetaillist
lang: en
section: "Guides and API references > API references > System > Security > Device Certificate Kit > C API > Structs"
updated: "2026-12-02 12:02:20"
---
# OH_CM_CredentialDetailList

```
typedef struct {...} OH_CM_CredentialDetailList
```

#### Overview

Defines a struct for the certificate credential detail list.

**Since**: 22

**Related module**: [CertManagerType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-certmanagertype)

**Header file**: [cm_native_type.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-cm-native-type-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| uint32_t credentialCount | Number of certificate credential details. |
| [OH_CM_Credential](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-certmanagertype-oh-cm-credential) *credential | Pointer to the certificate credential detail list. |

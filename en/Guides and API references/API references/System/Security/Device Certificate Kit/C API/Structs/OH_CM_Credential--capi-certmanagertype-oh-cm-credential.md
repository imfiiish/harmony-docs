---
title: "OH_CM_Credential"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-certmanagertype-oh-cm-credential
fileName: capi-certmanagertype-oh-cm-credential
lang: en
section: "Guides and API references > API references > System > Security > Device Certificate Kit > C API > Structs"
updated: "2026-12-02 12:02:18"
---
# OH_CM_Credential

```
typedef struct {...} OH_CM_Credential
```

#### Overview

Defines a struct for the certificate credential details.

**Since**: 22

**Related module**: [CertManagerType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-certmanagertype)

**Header file**: [cm_native_type.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-cm-native-type-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| uint32_t isExist | Whether a certificate data exists. **0**: no; **1**: yes. |
| char type[OH_CM_MAX_LEN_TYPE_NAME] | Type of a credential. The value contains up to 1025 bytes, including the terminator **'\0'**. |
| char alias[OH_CM_MAX_LEN_CERT_ALIAS] | Alias of a credential. The value contains up to 129 bytes, including the terminator **'\0'**. |
| char keyUri[OH_CM_MAX_LEN_URI] | URI of a credential. The value contains up to 256 bytes, including the terminator **'\0'**. |
| uint32_t certNum | Number of certificates contained in the credential. |
| uint32_t keyNum | Number of keys contained in the credential. |
| [OH_CM_Blob](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-certmanagertype-oh-cm-blob) credData | Binary data of a credential. The value contains up to 20480 bytes. |
| [OH_CM_CertificatePurpose](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-cm-native-type-h#oh_cm_certificatepurpose) certPurpose | Purpose of a certificate credential. |

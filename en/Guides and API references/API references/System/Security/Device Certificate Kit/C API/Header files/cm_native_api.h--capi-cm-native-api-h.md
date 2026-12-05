---
title: "cm_native_api.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-cm-native-api-h
fileName: capi-cm-native-api-h
lang: en
section: "Guides and API references > API references > System > Security > Device Certificate Kit > C API > Header files"
updated: "2026-12-02 12:02:06"
---
# cm_native_api.h

#### Overview

Declares the APIs used to obtain details of specific certificates.

**File to include**: <device_certificate/certmanager/cm_native_api.h>

**Library:** libohcert_manager.z.so

**System capability**: SystemCapability.Security.CertificateManager

**Since**: 22

**Related module**: [CertManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-certmanager)

#### Summary

#### Functions

| Name | Description |
| --- | --- |
| [int32_t OH_CertManager_GetUkeyCertificate(const OH_CM_Blob *keyUri, const OH_CM_UkeyInfo *ukeyInfo, OH_CM_CredentialDetailList *certificateList)](#oh_certmanager_getukeycertificate) | Obtains the detail list of USB certificate credentials. |
| [int32_t OH_CertManager_GetPrivateCertificate(const OH_CM_Blob *keyUri, OH_CM_Credential *certificate)](#oh_certmanager_getprivatecertificate) | Obtains the details of a private certificate credential of a specific application. |
| [int32_t OH_CertManager_GetPublicCertificate(const OH_CM_Blob *keyUri, OH_CM_Credential *certificate)](#oh_certmanager_getpubliccertificate) | Obtains the details of a public certificate credential of a specific user. |
| [void OH_CertManager_FreeUkeyCertificate(OH_CM_CredentialDetailList *certificateList)](#oh_certmanager_freeukeycertificate) | Destroys the certificate detail list. |
| [void OH_CertManager_FreeCredential(OH_CM_Credential *certificate)](#oh_certmanager_freecredential) | Destroys the certificate details. |

#### Function Description

#### OH_CertManager_GetUkeyCertificate()

```
int32_t OH_CertManager_GetUkeyCertificate(const OH_CM_Blob *keyUri, const OH_CM_UkeyInfo *ukeyInfo, OH_CM_CredentialDetailList *certificateList)
```

**Description**

Obtains the detail list of USB certificate credentials.

**Required permissions**: ohos.permission.ACCESS_CERT_MANAGER

**Since**: 22

**Parameters**

| Parameter | Description |
| --- | --- |
| [const OH_CM_Blob](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-certmanagertype-oh-cm-blob) *keyUri | Pointer to the URI that stores the USB certificate credentials, in string format. |
| [const OH_CM_UkeyInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-certmanagertype-oh-cm-ukeyinfo) *ukeyInfo | Pointer to the property information of the USB certificate credential. |
| [OH_CM_CredentialDetailList](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-certmanagertype-oh-cm-credentialdetaillist) *certificateList | Pointer to the USB certificate credential detail list obtained. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | [OH_CM_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-cm-native-type-h#oh_cm_errorcode): **OH_CM_SUCCESS = 0**: Operation successful. **OH_CM_HAS_NO_PERMISSION = 201**: Permission verification failed. **OH_CM_CAPABILITY_NOT_SUPPORTED = 801**: The device is not supported. **OH_CM_PARAMETER_VALIDATION_FAILED = 17500011**: Input parameter verification failed. Possible causes: 1. Incorrect parameter format. 2. Invalid parameter value range. **OH_CM_INNER_FAILURE = 17500001**: Internal error. Possible causes: 1. IPC failed. 2. Memory operation error. 3. File operation error. **OH_CM_NOT_FOUND = 17500002**: The certificate does not exist. **OH_CM_ACCESS_UKEY_SERVICE_FAILED = 17500010**: Failed to access the USB certificate credential. |

#### OH_CertManager_GetPrivateCertificate()

```
int32_t OH_CertManager_GetPrivateCertificate(const OH_CM_Blob *keyUri, OH_CM_Credential *certificate)
```

**Description**

Obtains the details of a private certificate credential of a specific application.

**Required permissions**: ohos.permission.ACCESS_CERT_MANAGER

**Since**: 22

**Parameters**

| Parameter | Description |
| --- | --- |
| [const OH_CM_Blob](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-certmanagertype-oh-cm-blob) *keyUri | Pointer to the URI that stores the application's private certificate credentials, in string format. |
| [OH_CM_Credential](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-certmanagertype-oh-cm-credential) *certificate | Pointer to the details of the application's private credentials obtained. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | [OH_CM_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-cm-native-type-h#oh_cm_errorcode): **OH_CM_SUCCESS = 0**: Operation successful. **OH_CM_HAS_NO_PERMISSION = 201**: Permission verification failed. **OH_CM_PARAMETER_VALIDATION_FAILED = 17500011**: Input parameter verification failed. Possible causes: 1. Incorrect parameter format. 2. Invalid parameter value range. **OH_CM_INNER_FAILURE = 17500001**: Internal error. Possible causes: 1. IPC failed. 2. Memory operation error. 3. File operation error. **OH_CM_NOT_FOUND = 17500002**: The certificate does not exist. |

#### OH_CertManager_GetPublicCertificate()

```
int32_t OH_CertManager_GetPublicCertificate(const OH_CM_Blob *keyUri, OH_CM_Credential *certificate)
```

**Description**

Obtains the details of a public certificate credential of a specific user.

**Required permissions**: ohos.permission.ACCESS_CERT_MANAGER

**Since**: 22

**Parameters**

| Parameter | Description |
| --- | --- |
| [const OH_CM_Blob](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-certmanagertype-oh-cm-blob) *keyUri | Pointer to the URI that stores the user's public certificate credentials, in string format. |
| [OH_CM_Credential](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-certmanagertype-oh-cm-credential) *certificate | Pointer to the details of the user's public certificate credential obtained. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | [OH_CM_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-cm-native-type-h#oh_cm_errorcode): **OH_CM_SUCCESS = 0**: Operation successful. **OH_CM_HAS_NO_PERMISSION = 201**: Permission verification failed. **OH_CM_PARAMETER_VALIDATION_FAILED = 17500011**: Input parameter verification failed. Possible causes: 1. Incorrect parameter format. 2. Invalid parameter value range. **OH_CM_INNER_FAILURE = 17500001**: Internal error. Possible causes: 1. IPC failed. 2. Memory operation error. 3. File operation error. **OH_CM_NOT_FOUND = 17500002**: The certificate does not exist. **OH_CM_NO_AUTHORIZATION = 17500005**: The application is not authorized. |

#### OH_CertManager_FreeUkeyCertificate()

```
void OH_CertManager_FreeUkeyCertificate(OH_CM_CredentialDetailList *certificateList)
```

**Description**

Destroys the certificate detail list.

**Since**: 22

**Parameters**

| Parameter | Description |
| --- | --- |
| [OH_CM_CredentialDetailList](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-certmanagertype-oh-cm-credentialdetaillist) *certificateList | List of certificate credential details to be destroyed. |

#### OH_CertManager_FreeCredential()

```
void OH_CertManager_FreeCredential(OH_CM_Credential *certificate)
```

**Description**

Describes details about destroying a certificate credential.

**Since**: 22

**Parameters**

| Parameter | Description |
| --- | --- |
| [OH_CM_Credential](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-certmanagertype-oh-cm-credential) *certificate | Pointer to the certificate credential details to be destroyed. |

---
title: "native_huks_api.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-huks-api-h
fileName: capi-native-huks-api-h
lang: en
section: "Guides and API references > API references > System > Security > Universal Keystore Kit > C APIs > Header Files"
updated: "2026-12-02 12:02:20"
---
# native_huks_api.h

#### Overview

Declares the APIs used to access HUKS.

**File to include**: <huks/native_huks_api.h>

**Library**: libhuks_ndk.z.so

**System capability:** SystemCapability.Security.Huks.Core

**Since**: 9

**Related module**: [HuksKeyApi](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hukskeyapi)

#### Summary

#### Functions

| Name | Description |
| --- | --- |
| [struct OH_Huks_Result OH_Huks_GetSdkVersion(struct OH_Huks_Blob *sdkVersion)](#oh_huks_getsdkversion) | Obtains the current HUKS SDK version number. |
| [struct OH_Huks_Result OH_Huks_GenerateKeyItem(const struct OH_Huks_Blob *keyAlias, const struct OH_Huks_ParamSet *paramSetIn, struct OH_Huks_ParamSet *paramSetOut)](#oh_huks_generatekeyitem) | Generates a key. |
| [struct OH_Huks_Result OH_Huks_ImportKeyItem(const struct OH_Huks_Blob *keyAlias, const struct OH_Huks_ParamSet *paramSet, const struct OH_Huks_Blob *key)](#oh_huks_importkeyitem) | Imports a key in plaintext. |
| [struct OH_Huks_Result OH_Huks_ImportWrappedKeyItem(const struct OH_Huks_Blob *keyAlias, const struct OH_Huks_Blob *wrappingKeyAlias, const struct OH_Huks_ParamSet *paramSet, const struct OH_Huks_Blob *wrappedKeyData)](#oh_huks_importwrappedkeyitem) | Imports a key in ciphertext. |
| [struct OH_Huks_Result OH_Huks_ExportPublicKeyItem(const struct OH_Huks_Blob *keyAlias, const struct OH_Huks_ParamSet *paramSet, struct OH_Huks_Blob *key)](#oh_huks_exportpublickeyitem) | Exports the public key. |
| [struct OH_Huks_Result OH_Huks_DeleteKeyItem(const struct OH_Huks_Blob *keyAlias, const struct OH_Huks_ParamSet *paramSet)](#oh_huks_deletekeyitem) | Deletes a key. |
| [struct OH_Huks_Result OH_Huks_GetKeyItemParamSet(const struct OH_Huks_Blob *keyAlias, const struct OH_Huks_ParamSet *paramSetIn, struct OH_Huks_ParamSet *paramSetOut)](#oh_huks_getkeyitemparamset) | Obtains the properties of a key. |
| [struct OH_Huks_Result OH_Huks_IsKeyItemExist(const struct OH_Huks_Blob *keyAlias, const struct OH_Huks_ParamSet *paramSet)](#oh_huks_iskeyitemexist) | Checks whether a key exists. |
| [struct OH_Huks_Result OH_Huks_AttestKeyItem(const struct OH_Huks_Blob *keyAlias, const struct OH_Huks_ParamSet *paramSet, struct OH_Huks_CertChain *certChain)](#oh_huks_attestkeyitem) | Obtains the certificate chain of a key. This API is open only to system applications. |
| [struct OH_Huks_Result OH_Huks_AnonAttestKeyItem(const struct OH_Huks_Blob *keyAlias, const struct OH_Huks_ParamSet *paramSet, struct OH_Huks_CertChain *certChain)](#oh_huks_anonattestkeyitem) | Obtains the certificate chain of a key. This function involves time-consuming network operation. The caller can obtain the certificate chain through an asynchronous thread. |
| [struct OH_Huks_Result OH_Huks_InitSession(const struct OH_Huks_Blob *keyAlias, const struct OH_Huks_ParamSet *paramSet, struct OH_Huks_Blob *handle, struct OH_Huks_Blob *token)](#oh_huks_initsession) | Initializes a key session. This function returns a session handle (mandatory) and a challenge value (optional). |
| [struct OH_Huks_Result OH_Huks_UpdateSession(const struct OH_Huks_Blob *handle, const struct OH_Huks_ParamSet *paramSet, const struct OH_Huks_Blob *inData, struct OH_Huks_Blob *outData)](#oh_huks_updatesession) | Adds data by segment for the key operation, performs the related key operation, and outputs the processed data. |
| [struct OH_Huks_Result OH_Huks_FinishSession(const struct OH_Huks_Blob *handle, const struct OH_Huks_ParamSet *paramSet, const struct OH_Huks_Blob *inData, struct OH_Huks_Blob *outData)](#oh_huks_finishsession) | Finishes a key session. |
| [struct OH_Huks_Result OH_Huks_AbortSession(const struct OH_Huks_Blob *handle, const struct OH_Huks_ParamSet *paramSet)](#oh_huks_abortsession) | Aborts a key session. |
| [struct OH_Huks_Result OH_Huks_ListAliases(const struct OH_Huks_ParamSet *paramSet, struct OH_Huks_KeyAliasSet **outData)](#oh_huks_listaliases) | Obtains the key alias set. |
| [struct OH_Huks_Result OH_Huks_WrapKey(const struct OH_Huks_Blob *keyAlias, const struct OH_Huks_ParamSet *paramSet, struct OH_Huks_Blob *wrappedKey)](#oh_huks_wrapkey) | Exports a wrapped key. |
| [struct OH_Huks_Result OH_Huks_UnwrapKey(const struct OH_Huks_Blob *keyAlias, const struct OH_Huks_ParamSet *paramSet, struct OH_Huks_Blob *wrappedKey)](#oh_huks_unwrapkey) | Imports a wrapped key. |

#### Function Description

#### OH_Huks_GetSdkVersion()

```
struct OH_Huks_Result OH_Huks_GetSdkVersion(struct OH_Huks_Blob *sdkVersion)
```

**Description**

Obtains the current HUKS SDK version number.

**Since**: 9

**Parameters**

| Name | Description |
| --- | --- |
| [struct OH_Huks_Blob](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hukstypeapi-oh-huks-blob) *sdkVersion | Pointer to the SDK version (string) obtained. |

**Returns**

| Type | Description |
| --- | --- |
| [struct OH_Huks_Result](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hukstypeapi-oh-huks-result) | Possible error codes (**errorCode**): **OH_HUKS_SUCCESS 0**: Operation successful. **OH_HUKS_ERR_CODE_ILLEGAL_ARGUMENT 401**: The value of **sdkVersion** or **sdkVersion->data** is null, or the value of **sdkVersion->size** is too small. |

#### OH_Huks_GenerateKeyItem()

```
struct OH_Huks_Result OH_Huks_GenerateKeyItem(const struct OH_Huks_Blob *keyAlias, const struct OH_Huks_ParamSet *paramSetIn, struct OH_Huks_ParamSet *paramSetOut)
```

**Description**

Generates a key.

**Since**: 9

**Parameters**

| Name | Description |
| --- | --- |
| [const struct OH_Huks_Blob](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hukstypeapi-oh-huks-blob) *keyAlias | Pointer to the alias of the key to generate. The alias must be unique in the process of the service. |
| [const struct OH_Huks_ParamSet](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hukstypeapi-oh-huks-paramset) *paramSetIn | Pointer to the parameters for generating the key. |
| [struct OH_Huks_ParamSet](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hukstypeapi-oh-huks-paramset) *paramSetOut | If a temporary key is generated, this parameter stores the key data. If a non-temporary key is generated, this parameter can be left empty. |

**Returns**

| Type | Description |
| --- | --- |
| [struct OH_Huks_Result](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hukstypeapi-oh-huks-result) | Possible error codes (**errorCode**): **OH_HUKS_SUCCESS 0**: Operation successful. **OH_HUKS_ERR_CODE_ILLEGAL_ARGUMENT 401**: The **keyAlias**, **paramSetIn**, or **paramSetOut** parameter is invalid. **OH_HUKS_ERR_CODE_FEATURE_NOT_SUPPORTED 12000001**: This feature is not supported currently. **OH_HUKS_ERR_CODE_MISSING_CRYPTO_ALG_ARGUMENT 12000002**: Failed to obtain the key parameter. **OH_HUKS_ERR_CODE_INVALID_CRYPTO_ALG_ARGUMENT 12000003**: The key parameter is invalid. **OH_HUKS_ERR_CODE_FILE_OPERATION_FAIL 12000004**: Failed to delete or write the file. **OH_HUKS_ERR_CODE_COMMUNICATION_FAIL 12000005**: IPC communication failed. **OH_HUKS_ERR_CODE_CRYPTO_FAIL 12000006**: The encryption engine fails. **OH_HUKS_ERR_CODE_ITEM_NOT_EXIST 12000011**: The basic key file does not exist. **OH_HUKS_ERR_CODE_INTERNAL_ERROR 12000012**: The device environment or input parameters are abnormal. **OH_HUKS_ERR_CODE_INSUFFICIENT_MEMORY 12000014**: Insufficient memory. **OH_HUKS_ERR_CODE_CALL_SERVICE_FAILED 12000015**: Failed to connect to the user IAM. **OH_HUKS_ERR_CODE_DEVICE_PASSWORD_UNSET 12000016**: No device password is set. **OH_HUKS_ERR_CODE_KEY_ALREADY_EXIST 12000017**: A key with the same name already exists. (This error code is added in API version 20.) **OH_HUKS_ERR_CODE_INVALID_ARGUMENT 12000018**: The group name specified by accessing the group tag is invalid. (This error code is added in API version 23.) |

#### OH_Huks_ImportKeyItem()

```
struct OH_Huks_Result OH_Huks_ImportKeyItem(const struct OH_Huks_Blob *keyAlias, const struct OH_Huks_ParamSet *paramSet, const struct OH_Huks_Blob *key)
```

**Description**

Imports a key in plaintext.

**Since**: 9

**Parameters**

| Name | Description |
| --- | --- |
| [const struct OH_Huks_Blob](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hukstypeapi-oh-huks-blob) *keyAlias | Pointer to the alias of the key to import. The alias must be unique in the process of the service. |
| [const struct OH_Huks_ParamSet](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hukstypeapi-oh-huks-paramset) *paramSet | Pointer to the parameters of the key to import. |
| [const struct OH_Huks_Blob](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hukstypeapi-oh-huks-blob) *key | Pointer to the data of the key to import, complying with the format requirements of HUKS. For details, see [native_huks_type.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-huks-type-h). |

**Returns**

| Type | Description |
| --- | --- |
| [struct OH_Huks_Result](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hukstypeapi-oh-huks-result) | Possible error codes (**errorCode**): **OH_HUKS_SUCCESS 0**: Operation successful. **OH_HUKS_ERR_CODE_ILLEGAL_ARGUMENT 401**: The **keyAlias**, **paramSet**, or **key** parameter is invalid. **OH_HUKS_ERR_CODE_FEATURE_NOT_SUPPORTED 12000001**: This feature is not supported currently. **OH_HUKS_ERR_CODE_MISSING_CRYPTO_ALG_ARGUMENT 12000002**: Failed to obtain the key parameter. **OH_HUKS_ERR_CODE_INVALID_CRYPTO_ALG_ARGUMENT 12000003**: The key parameter is invalid. **OH_HUKS_ERR_CODE_FILE_OPERATION_FAIL 12000004**: Failed to delete or write the file. **OH_HUKS_ERR_CODE_COMMUNICATION_FAIL 12000005**: IPC communication failed. **OH_HUKS_ERR_CODE_INTERNAL_ERROR 12000012**: The device environment or input parameters are abnormal. **OH_HUKS_ERR_CODE_INSUFFICIENT_MEMORY 12000014**: Insufficient memory. **OH_HUKS_ERR_CODE_CALL_SERVICE_FAILED 12000015**: Failed to connect to the user IAM. **OH_HUKS_ERR_CODE_KEY_ALREADY_EXIST 12000017**: A key with the same name already exists. (This error code is added in API version 20.) **OH_HUKS_ERR_CODE_INVALID_ARGUMENT 12000018**: The group name specified by accessing the group tag is invalid. (This error code is added in API version 23.) |

#### OH_Huks_ImportWrappedKeyItem()

```
struct OH_Huks_Result OH_Huks_ImportWrappedKeyItem(const struct OH_Huks_Blob *keyAlias, const struct OH_Huks_Blob *wrappingKeyAlias, const struct OH_Huks_ParamSet *paramSet, const struct OH_Huks_Blob *wrappedKeyData)
```

**Description**

Imports a key in ciphertext.

**Since**: 9

**Parameters**

| Name | Description |
| --- | --- |
| [const struct OH_Huks_Blob](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hukstypeapi-oh-huks-blob) *keyAlias | Pointer to the alias of the key to import. The alias must be unique in the process of the service. |
| [const struct OH_Huks_Blob](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hukstypeapi-oh-huks-blob) *wrappingKeyAlias | Pointer to the alias of the key used for key agreement or digital envelope decryption. The negotiated or decrypted key is then used to decrypt the key to import. |
| [const struct OH_Huks_ParamSet](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hukstypeapi-oh-huks-paramset) *paramSet | Pointer to the parameters for importing the key in ciphertext. |
| [const struct OH_Huks_Blob](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hukstypeapi-oh-huks-blob) *wrappedKeyData | Pointer to the wrapped key data to import, complying with the format requirements of HUKS. For details, see [OH_Huks_AlgSuite](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-huks-type-h#oh_huks_algsuite). |

**Returns**

| Type | Description |
| --- | --- |
| [struct OH_Huks_Result](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hukstypeapi-oh-huks-result) | Possible error codes (**errorCode**): **OH_HUKS_SUCCESS 0**: Operation successful. **OH_HUKS_ERR_CODE_ILLEGAL_ARGUMENT 401**: One or more of the **keyAlias**, **wrappingKeyAlias**, **paramSet**, and **wrappedKeyData** parameters are invalid. **OH_HUKS_ERR_CODE_FEATURE_NOT_SUPPORTED 12000001**: This feature is not supported currently. **OH_HUKS_ERR_CODE_MISSING_CRYPTO_ALG_ARGUMENT 12000002**: Failed to obtain the key parameter. **OH_HUKS_ERR_CODE_INVALID_CRYPTO_ALG_ARGUMENT 12000003**: The key parameter is invalid. **OH_HUKS_ERR_CODE_FILE_OPERATION_FAIL 12000004**: Failed to delete or write the file. **OH_HUKS_ERR_CODE_COMMUNICATION_FAIL 12000005**: IPC communication failed. **OH_HUKS_ERR_CODE_CRYPTO_FAIL 12000006**: The encryption engine fails. **OH_HUKS_ERR_CODE_INTERNAL_ERROR 12000012**: The device environment or input parameters are abnormal. **OH_HUKS_ERR_CODE_INSUFFICIENT_MEMORY 12000014**: Insufficient memory. **OH_HUKS_ERR_CODE_CALL_SERVICE_FAILED 12000015**: Failed to connect to the user IAM. **OH_HUKS_ERR_CODE_KEY_ALREADY_EXIST 12000017**: A key with the same name already exists. (This error code is added in API version 20.) **OH_HUKS_ERR_CODE_INVALID_ARGUMENT 12000018**: The group name specified by accessing the group tag is invalid. (This error code is added in API version 23.) |

#### OH_Huks_ExportPublicKeyItem()

```
struct OH_Huks_Result OH_Huks_ExportPublicKeyItem(const struct OH_Huks_Blob *keyAlias, const struct OH_Huks_ParamSet *paramSet, struct OH_Huks_Blob *key)
```

**Description**

Exports the public key.

**Since**: 9

**Parameters**

| Name | Description |
| --- | --- |
| [const struct OH_Huks_Blob](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hukstypeapi-oh-huks-blob) *keyAlias | Pointer to the alias of the public key to export. It must be the same as the alias used for generating the key. |
| [const struct OH_Huks_ParamSet](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hukstypeapi-oh-huks-paramset) *paramSet | Pointer to the parameters for exporting the public key. |
| [struct OH_Huks_Blob](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hukstypeapi-oh-huks-blob) *key | Pointer to the public key exported. |

**Returns**

| Type | Description |
| --- | --- |
| [struct OH_Huks_Result](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hukstypeapi-oh-huks-result) | Possible error codes (**errorCode**): **OH_HUKS_SUCCESS 0**: Operation successful. **OH_HUKS_ERR_CODE_ILLEGAL_ARGUMENT 401**: The **keyAlias**, **paramSet**, or **key** parameter is invalid. **OH_HUKS_ERR_CODE_FEATURE_NOT_SUPPORTED 12000001**: This feature is not supported currently. **OH_HUKS_ERR_CODE_MISSING_CRYPTO_ALG_ARGUMENT 12000002**: Failed to obtain the key parameter. **OH_HUKS_ERR_CODE_INVALID_CRYPTO_ALG_ARGUMENT 12000003**: The key parameter is invalid. **OH_HUKS_ERR_CODE_COMMUNICATION_FAIL 12000005**: IPC communication failed. **OH_HUKS_ERR_CODE_ITEM_NOT_EXIST 12000011**: The key file does not exist. **OH_HUKS_ERR_CODE_INTERNAL_ERROR 12000012**: The device environment or input parameters are abnormal. **OH_HUKS_ERR_CODE_INSUFFICIENT_MEMORY 12000014**: Insufficient memory. **OH_HUKS_ERR_CODE_INVALID_ARGUMENT 12000018**: The group name specified by accessing the group tag is invalid. (This error code is added in API version 23.) |

#### OH_Huks_DeleteKeyItem()

```
struct OH_Huks_Result OH_Huks_DeleteKeyItem(const struct OH_Huks_Blob *keyAlias, const struct OH_Huks_ParamSet *paramSet)
```

**Description**

Deletes a key.

**Since**: 9

**Parameters**

| Name | Description |
| --- | --- |
| [const struct OH_Huks_Blob](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hukstypeapi-oh-huks-blob) *keyAlias | Pointer to the alias of the key to delete. It must be the same as the alias used for generating the key. |
| [const struct OH_Huks_ParamSet](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hukstypeapi-oh-huks-paramset) *paramSet | Pointer to the parameters for deleting the key. By default, this parameter is a null pointer. The default key storage level is [OH_HUKS_AUTH_STORAGE_LEVEL_CE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-huks-type-h#oh_huks_authstoragelevel). |

**Returns**

| Type | Description |
| --- | --- |
| [struct OH_Huks_Result](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hukstypeapi-oh-huks-result) | Possible error codes (**errorCode**): **OH_HUKS_SUCCESS 0**: Operation successful. **OH_HUKS_ERR_CODE_ILLEGAL_ARGUMENT 401**: The **keyAlias** or **paramSet** parameter is invalid. **OH_HUKS_ERR_CODE_MISSING_CRYPTO_ALG_ARGUMENT 12000002**: Failed to obtain the key parameter. **OH_HUKS_ERR_CODE_INVALID_CRYPTO_ALG_ARGUMENT 12000003**: The key parameter is invalid. **OH_HUKS_ERR_CODE_COMMUNICATION_FAIL 12000005**: IPC communication failed. **OH_HUKS_ERR_CODE_ITEM_NOT_EXIST 12000011**: The key file does not exist. **OH_HUKS_ERR_CODE_INTERNAL_ERROR 12000012**: The device environment or input parameters are abnormal. **OH_HUKS_ERR_CODE_INSUFFICIENT_MEMORY 12000014**: Insufficient memory. **OH_HUKS_ERR_CODE_INVALID_ARGUMENT 12000018**: The group name specified by accessing the group tag is invalid. (This error code is added in API version 23.) |

#### OH_Huks_GetKeyItemParamSet()

```
struct OH_Huks_Result OH_Huks_GetKeyItemParamSet(const struct OH_Huks_Blob *keyAlias, const struct OH_Huks_ParamSet *paramSetIn, struct OH_Huks_ParamSet *paramSetOut)
```

**Description**

Obtains the properties of a key.

**Since**: 9

**Parameters**

| Name | Description |
| --- | --- |
| [const struct OH_Huks_Blob](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hukstypeapi-oh-huks-blob) *keyAlias | Pointer to the alias of the target key. |
| [const struct OH_Huks_ParamSet](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hukstypeapi-oh-huks-paramset) *paramSetIn | Pointer to the tag required for obtaining the properties. By default, this parameter is a null pointer. |
| [struct OH_Huks_ParamSet](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hukstypeapi-oh-huks-paramset) *paramSetOut | Pointer to the key properties obtained. |

**Returns**

| Type | Description |
| --- | --- |
| [struct OH_Huks_Result](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hukstypeapi-oh-huks-result) | Possible error codes (**errorCode**): **OH_HUKS_SUCCESS 0**: Operation successful. **OH_HUKS_ERR_CODE_ILLEGAL_ARGUMENT 401**: The **keyAlias**, **paramSetIn**, or **paramSetOut** parameter is invalid. **OH_HUKS_ERR_CODE_FEATURE_NOT_SUPPORTED 12000001**: This feature is not supported currently. **OH_HUKS_ERR_CODE_MISSING_CRYPTO_ALG_ARGUMENT 12000002**: Failed to obtain the key parameter. **OH_HUKS_ERR_CODE_INVALID_CRYPTO_ALG_ARGUMENT 12000003**: The key parameter is invalid. **OH_HUKS_ERR_CODE_COMMUNICATION_FAIL 12000005**: IPC communication failed. **OH_HUKS_ERR_CODE_ITEM_NOT_EXIST 12000011**: The key file does not exist. **OH_HUKS_ERR_CODE_INTERNAL_ERROR 12000012**: The device environment or input parameters are abnormal. **OH_HUKS_ERR_CODE_INSUFFICIENT_MEMORY 12000014**: Insufficient memory. **OH_HUKS_ERR_CODE_INVALID_ARGUMENT 12000018**: The group name specified by accessing the group tag is invalid. (This error code is added in API version 23.) |

#### OH_Huks_IsKeyItemExist()

```
struct OH_Huks_Result OH_Huks_IsKeyItemExist(const struct OH_Huks_Blob *keyAlias, const struct OH_Huks_ParamSet *paramSet)
```

**Description**

Checks whether a key exists.

**Since**: 9

**Parameters**

| Name | Description |
| --- | --- |
| [const struct OH_Huks_Blob](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hukstypeapi-oh-huks-blob) *keyAlias | Pointer to the alias of the key to check. |
| [const struct OH_Huks_ParamSet](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hukstypeapi-oh-huks-paramset) *paramSet | Pointer to the parameters for checking the key. By default, this parameter is a null pointer. |

**Returns**

| Type | Description |
| --- | --- |
| [struct OH_Huks_Result](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hukstypeapi-oh-huks-result) | Possible error codes (**errorCode**): **OH_HUKS_SUCCESS 0**: Operation successful. **OH_HUKS_ERR_CODE_ILLEGAL_ARGUMENT 401**: The **keyAlias** or **paramSet** parameter is invalid. **OH_HUKS_ERR_CODE_MISSING_CRYPTO_ALG_ARGUMENT 12000002**: Failed to obtain the key parameter. **OH_HUKS_ERR_CODE_INVALID_CRYPTO_ALG_ARGUMENT 12000003**: The key parameter is invalid. **OH_HUKS_ERR_CODE_COMMUNICATION_FAIL 12000005**: IPC communication failed. **OH_HUKS_ERR_CODE_ITEM_NOT_EXIST 12000011**: The key file does not exist. **OH_HUKS_ERR_CODE_INTERNAL_ERROR 12000012**: The device environment or input parameters are abnormal. **OH_HUKS_ERR_CODE_INSUFFICIENT_MEMORY 12000014**: Insufficient memory. **OH_HUKS_ERR_CODE_INVALID_ARGUMENT 12000018**: The group name specified by accessing the group tag is invalid. (This error code is added in API version 23.) |

#### OH_Huks_AttestKeyItem()

```
struct OH_Huks_Result OH_Huks_AttestKeyItem(const struct OH_Huks_Blob *keyAlias, const struct OH_Huks_ParamSet *paramSet, struct OH_Huks_CertChain *certChain)
```

**Description**

Obtains the certificate chain of a key. This API is open only to system applications.

**Required permissions**: ohos.permission.ATTEST_KEY (available only for system applications)

**Since**: 9

The certificate chain generated during non-anonymous certificate key attestation contains the device identifier. You can determine the use, retention, and destruction of the device identifier. You need to describe the use purpose, retention policy, and destruction method in the privacy statement.

**Parameters**

| Name | Description |
| --- | --- |
| [const struct OH_Huks_Blob](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hukstypeapi-oh-huks-blob) *keyAlias | Pointer to the alias of the target key. |
| [const struct OH_Huks_ParamSet](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hukstypeapi-oh-huks-paramset) *paramSet | Pointer to the parameters for obtaining the certificate chain. |
| [struct OH_Huks_CertChain](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hukstypeapi-oh-huks-certchain) *certChain | Pointer to the certificate chain obtained. |

**Returns**

| Type | Description |
| --- | --- |
| [struct OH_Huks_Result](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hukstypeapi-oh-huks-result) | Possible error codes (**errorCode**): **OH_HUKS_SUCCESS 0**: Operation successful. **OH_HUKS_ERR_CODE_PERMISSION_FAIL 201**: Permission check failed. Request the permission first. **OH_HUKS_ERR_CODE_ILLEGAL_ARGUMENT 401**: The **keyAlias**, **paramSet**, or **certChain** parameter is invalid. **OH_HUKS_ERR_CODE_FEATURE_NOT_SUPPORTED 12000001**: This feature is not supported currently. **OH_HUKS_ERR_CODE_MISSING_CRYPTO_ALG_ARGUMENT 12000002**: Failed to obtain the key parameter. **OH_HUKS_ERR_CODE_INVALID_CRYPTO_ALG_ARGUMENT 12000003**: The key parameter is invalid. **OH_HUKS_ERR_CODE_COMMUNICATION_FAIL 12000005**: IPC communication failed. **OH_HUKS_ERR_CODE_CRYPTO_FAIL 12000006**: The encryption engine fails. **OH_HUKS_ERR_CODE_ITEM_NOT_EXIST 12000011**: The key file does not exist. **OH_HUKS_ERR_CODE_INTERNAL_ERROR 12000012**: The device environment or input parameters are abnormal. **OH_HUKS_ERR_CODE_INSUFFICIENT_MEMORY 12000014**: Insufficient memory. **OH_HUKS_ERR_CODE_INVALID_ARGUMENT 12000018**: The group name specified by accessing the group tag is invalid. (This error code is added in API version 23.) |

#### OH_Huks_AnonAttestKeyItem()

```
struct OH_Huks_Result OH_Huks_AnonAttestKeyItem(const struct OH_Huks_Blob *keyAlias, const struct OH_Huks_ParamSet *paramSet, struct OH_Huks_CertChain *certChain)
```

**Description**

Obtains the certificate chain of a key.

This function involves time-consuming network operation. The caller can obtain the certificate chain through an asynchronous thread.

**Since**: 11

**Parameters**

| Name | Description |
| --- | --- |
| [const struct OH_Huks_Blob](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hukstypeapi-oh-huks-blob) *keyAlias | Pointer to the alias of the target key. |
| [const struct OH_Huks_ParamSet](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hukstypeapi-oh-huks-paramset) *paramSet | Pointer to the parameters for obtaining the certificate chain. |
| [struct OH_Huks_CertChain](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hukstypeapi-oh-huks-certchain) *certChain | Pointer to the certificate chain obtained. |

**Returns**

| Type | Description |
| --- | --- |
| [struct OH_Huks_Result](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hukstypeapi-oh-huks-result) | Possible error codes (**errorCode**): **OH_HUKS_SUCCESS 0**: Operation successful. **OH_HUKS_ERR_CODE_ILLEGAL_ARGUMENT 401**: The **keyAlias**, **paramSet**, or **certChain** parameter is invalid. **OH_HUKS_ERR_CODE_FEATURE_NOT_SUPPORTED 12000001**: This feature is not supported currently. **OH_HUKS_ERR_CODE_MISSING_CRYPTO_ALG_ARGUMENT 12000002**: Failed to obtain the key parameter. **OH_HUKS_ERR_CODE_INVALID_CRYPTO_ALG_ARGUMENT 12000003**: The key parameter is invalid. **OH_HUKS_ERR_CODE_COMMUNICATION_FAIL 12000005**: IPC communication failed. **OH_HUKS_ERR_CODE_CRYPTO_FAIL 12000006**: The encryption engine fails. **OH_HUKS_ERR_CODE_ITEM_NOT_EXIST 12000011**: The key file does not exist. **OH_HUKS_ERR_CODE_INTERNAL_ERROR 12000012**: The device environment or input parameters are abnormal. **OH_HUKS_ERR_CODE_INSUFFICIENT_MEMORY 12000014**: Insufficient memory. **OH_HUKS_ERR_CODE_INVALID_ARGUMENT 12000018**: The group name specified by accessing the group tag is invalid. (This error code is added in API version 23.) |

#### OH_Huks_InitSession()

```
struct OH_Huks_Result OH_Huks_InitSession(const struct OH_Huks_Blob *keyAlias, const struct OH_Huks_ParamSet *paramSet, struct OH_Huks_Blob *handle, struct OH_Huks_Blob *token)
```

**Description**

Initializes a key session. This function returns a session handle (mandatory) and a challenge value (optional).

**Since**: 9

**Parameters**

| Name | Description |
| --- | --- |
| [const struct OH_Huks_Blob](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hukstypeapi-oh-huks-blob) *keyAlias | Pointer to the alias of the key to be operated. |
| [const struct OH_Huks_ParamSet](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hukstypeapi-oh-huks-paramset) *paramSet | Pointer to the parameters for the initialization operation. |
| [struct OH_Huks_Blob](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hukstypeapi-oh-huks-blob) *handle | Pointer to the handle to the key session. This handle is required for subsequent operations of the same key, including [OH_Huks_UpdateSession](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-huks-api-h#oh_huks_updatesession), [OH_Huks_FinishSession](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-huks-api-h#oh_huks_finishsession) and [OH_Huks_AbortSession](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-huks-api-h#oh_huks_abortsession). |
| [struct OH_Huks_Blob](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hukstypeapi-oh-huks-blob) *token | Pointer to the token used for key access control. |

**Returns**

| Type | Description |
| --- | --- |
| [struct OH_Huks_Result](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hukstypeapi-oh-huks-result) | Possible error codes (**errorCode**): **OH_HUKS_SUCCESS 0**: Operation successful. **OH_HUKS_ERR_CODE_ILLEGAL_ARGUMENT 401**: The **keyAlias**, **paramSet**, **handle**, or **token** parameter is invalid. **OH_HUKS_ERR_CODE_FEATURE_NOT_SUPPORTED 12000001**: This feature is not supported currently. **OH_HUKS_ERR_CODE_MISSING_CRYPTO_ALG_ARGUMENT 12000002**: Failed to obtain the key parameter. **OH_HUKS_ERR_CODE_INVALID_CRYPTO_ALG_ARGUMENT 12000003**: The key parameter is invalid. **OH_HUKS_ERR_CODE_COMMUNICATION_FAIL 12000005**: IPC communication failed. **OH_HUKS_ERR_CODE_CRYPTO_FAIL 12000006**: The encryption engine fails. **OH_HUKS_ERR_CODE_SESSION_LIMIT 12000010**: Hit the session limit. **OH_HUKS_ERR_CODE_ITEM_NOT_EXIST 12000011**: The key file does not exist. **OH_HUKS_ERR_CODE_INTERNAL_ERROR 12000012**: The device environment or input parameters are abnormal. **OH_HUKS_ERR_CODE_INSUFFICIENT_MEMORY 12000014**: Insufficient memory. **OH_HUKS_ERR_CODE_INVALID_ARGUMENT 12000018**: The specified AEAD length is invalid or the group name specified by accessing the group tag is invalid. (This error code is added in API version 22.) **OH_HUKS_ERR_CODE_EXTERNAL_MODULE 12000020**: The provider or UKey internal execution fails. (This error code is added in API version 22.) **OH_HUKS_ERR_CODE_PIN_LOCKED 12000021**: The PIN is locked. (This error code is added in API version 22.) **OH_HUKS_ERR_CODE_PIN_NO_AUTH 12000023**: The PIN authentication fails. (This error code is added in API version 22.) **OH_HUKS_ERR_CODE_BUSY 12000024**: The resource in the provider or UKey is being used. (This error code is added in API version 22.) |

**Reference**

[OH_Huks_UpdateSession](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-huks-api-h#oh_huks_updatesession)

[OH_Huks_FinishSession](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-huks-api-h#oh_huks_finishsession)

[OH_Huks_AbortSession](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-huks-api-h#oh_huks_abortsession)

#### OH_Huks_UpdateSession()

```
struct OH_Huks_Result OH_Huks_UpdateSession(const struct OH_Huks_Blob *handle, const struct OH_Huks_ParamSet *paramSet, const struct OH_Huks_Blob *inData, struct OH_Huks_Blob *outData)
```

**Description**

Adds data by segment for the key operation, performs the related key operation, and outputs the processed data.

**Since**: 9

**Parameters**

| Name | Description |
| --- | --- |
| [const struct OH_Huks_Blob](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hukstypeapi-oh-huks-blob) *handle | Pointer to the key session handle, which is returned by [OH_Huks_InitSession](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-huks-api-h#oh_huks_initsession). |
| [const struct OH_Huks_ParamSet](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hukstypeapi-oh-huks-paramset) *paramSet | Pointer to the parameters required for the key operation. |
| [const struct OH_Huks_Blob](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hukstypeapi-oh-huks-blob) *inData | Pointer to the data to be processed. If there is a large amount of data to be processed, you can call this function multiple times to process data by segment. |
| [struct OH_Huks_Blob](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hukstypeapi-oh-huks-blob) *outData | Pointer to the output data. |

**Returns**

| Type | Description |
| --- | --- |
| [struct OH_Huks_Result](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hukstypeapi-oh-huks-result) | Possible error codes (**errorCode**): **OH_HUKS_SUCCESS 0**: Operation successful. **OH_HUKS_ERR_CODE_ILLEGAL_ARGUMENT 401**: Invalid **handle**, **paramSet**, **inData**, or **outData**. **OH_HUKS_ERR_CODE_FEATURE_NOT_SUPPORTED 12000001**: This feature is not supported currently. **OH_HUKS_ERR_CODE_MISSING_CRYPTO_ALG_ARGUMENT 12000002**: Failed to obtain the key parameter. **OH_HUKS_ERR_CODE_INVALID_CRYPTO_ALG_ARGUMENT 12000003**: The key parameter is invalid. **OH_HUKS_ERR_CODE_COMMUNICATION_FAIL 12000005**: IPC communication failed. **OH_HUKS_ERR_CODE_CRYPTO_FAIL 12000006**: The encryption engine fails. **OH_HUKS_ERR_CODE_KEY_AUTH_PERMANENTLY_INVALIDATED 12000007**: Failed to verify the authentication token information. **OH_HUKS_ERR_CODE_KEY_AUTH_VERIFY_FAILED 12000008**: Failed to verify the authentication token. **OH_HUKS_ERR_CODE_KEY_AUTH_TIME_OUT 12000009**: The authentication token times out. **OH_HUKS_ERR_CODE_ITEM_NOT_EXIST 12000011**: The key file or the handle does not exist. **OH_HUKS_ERR_CODE_INTERNAL_ERROR 12000012**: The device environment or input parameters are abnormal. **OH_HUKS_ERR_CODE_CREDENTIAL_NOT_EXIST 12000013**: The certificate does not exist. **OH_HUKS_ERR_CODE_INSUFFICIENT_MEMORY 12000014**: Insufficient memory. **OH_HUKS_ERR_CODE_DEVICE_PASSWORD_UNSET 12000016**: No device password is set. **OH_HUKS_ERR_CODE_INVALID_ARGUMENT 12000018**: The group name specified by accessing the group tag is invalid. (This error code is added in API version 23.) **OH_HUKS_ERR_CODE_EXTERNAL_MODULE 12000020**: The provider or UKey internal execution fails. (This error code is added in API version 22.) **OH_HUKS_ERR_CODE_PIN_LOCKED 12000021**: The PIN is locked. (This error code is added in API version 22.) **OH_HUKS_ERR_CODE_PIN_NO_AUTH 12000023**: The PIN authentication fails. (This error code is added in API version 22.) **OH_HUKS_ERR_CODE_BUSY 12000024**: The resource in the provider or UKey is being used. (This error code is added in API version 22.) |

**Reference**

[OH_Huks_InitSession](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-huks-api-h#oh_huks_initsession)

[OH_Huks_FinishSession](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-huks-api-h#oh_huks_finishsession)

[OH_Huks_AbortSession](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-huks-api-h#oh_huks_abortsession)

#### OH_Huks_FinishSession()

```
struct OH_Huks_Result OH_Huks_FinishSession(const struct OH_Huks_Blob *handle, const struct OH_Huks_ParamSet *paramSet, const struct OH_Huks_Blob *inData, struct OH_Huks_Blob *outData)
```

**Description**

Finishes a key session.

**Since**: 9

**Parameters**

| Name | Description |
| --- | --- |
| [const struct OH_Huks_Blob](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hukstypeapi-oh-huks-blob) *handle | Pointer to the key session handle, which is returned by [OH_Huks_InitSession](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-huks-api-h#oh_huks_initsession). |
| [const struct OH_Huks_ParamSet](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hukstypeapi-oh-huks-paramset) *paramSet | Pointer to the parameters required for the key operation. |
| [const struct OH_Huks_Blob](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hukstypeapi-oh-huks-blob) *inData | Pointer to the data to be passed in. |
| [struct OH_Huks_Blob](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hukstypeapi-oh-huks-blob) *outData | Pointer to the output data. |

**Returns**

| Type | Description |
| --- | --- |
| [struct OH_Huks_Result](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hukstypeapi-oh-huks-result) | Possible error codes (**errorCode**): **OH_HUKS_SUCCESS 0**: Operation successful. **OH_HUKS_ERR_CODE_ILLEGAL_ARGUMENT 401**: Invalid **handle**, **paramSet**, **inData**, or **outData**. **OH_HUKS_ERR_CODE_FEATURE_NOT_SUPPORTED 12000001**: This feature is not supported currently. **OH_HUKS_ERR_CODE_MISSING_CRYPTO_ALG_ARGUMENT 12000002**: Failed to obtain the key parameter. **OH_HUKS_ERR_CODE_INVALID_CRYPTO_ALG_ARGUMENT 12000003**: The key parameter is invalid. **OH_HUKS_ERR_CODE_COMMUNICATION_FAIL 12000005**: IPC communication failed. **OH_HUKS_ERR_CODE_CRYPTO_FAIL 12000006**: The encryption engine fails. **OH_HUKS_ERR_CODE_KEY_AUTH_PERMANENTLY_INVALIDATED 12000007**: Failed to verify the authentication token information. **OH_HUKS_ERR_CODE_KEY_AUTH_VERIFY_FAILED 12000008**: Failed to verify the authentication token. **OH_HUKS_ERR_CODE_KEY_AUTH_TIME_OUT 12000009**: The authentication token times out. **OH_HUKS_ERR_CODE_ITEM_NOT_EXIST 12000011**: The key file or the handle does not exist. **OH_HUKS_ERR_CODE_INTERNAL_ERROR 12000012**: The device environment or input parameters are abnormal. **OH_HUKS_ERR_CODE_CREDENTIAL_NOT_EXIST 12000013**: The certificate does not exist. **OH_HUKS_ERR_CODE_INSUFFICIENT_MEMORY 12000014**: Insufficient memory. **OH_HUKS_ERR_CODE_DEVICE_PASSWORD_UNSET 12000016**: No device password is set. **OH_HUKS_ERR_CODE_KEY_ALREADY_EXIST 12000017**: A key with the same name already exists. (This error code is added in API version 20.) **OH_HUKS_ERR_CODE_INVALID_ARGUMENT 12000018**: The group name specified by accessing the group tag is invalid. (This error code is added in API version 23.) **OH_HUKS_ERR_CODE_EXTERNAL_MODULE 12000020**: The provider or UKey internal execution fails. (This error code is added in API version 22.) **OH_HUKS_ERR_CODE_PIN_LOCKED 12000021**: The PIN is locked. (This error code is added in API version 22.) **OH_HUKS_ERR_CODE_PIN_NO_AUTH 12000023**: The PIN authentication fails. (This error code is added in API version 22.) **OH_HUKS_ERR_CODE_BUSY 12000024**: The resource in the provider or UKey is being used. (This error code is added in API version 22.) |

**Reference**

[OH_Huks_InitSession](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-huks-api-h#oh_huks_initsession)

[OH_Huks_UpdateSession](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-huks-api-h#oh_huks_updatesession)

[OH_Huks_AbortSession](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-huks-api-h#oh_huks_abortsession)

#### OH_Huks_AbortSession()

```
struct OH_Huks_Result OH_Huks_AbortSession(const struct OH_Huks_Blob *handle, const struct OH_Huks_ParamSet *paramSet)
```

**Description**

Aborts a key session.

**Since**: 9

**Parameters**

| Name | Description |
| --- | --- |
| [const struct OH_Huks_Blob](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hukstypeapi-oh-huks-blob) *handle | Pointer to the key session handle, which is returned by [OH_Huks_InitSession](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-huks-api-h#oh_huks_initsession). |
| [const struct OH_Huks_ParamSet](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hukstypeapi-oh-huks-paramset) *paramSet | Pointer to the parameter set for aborting the key session. By default, this parameter is a null pointer. |

**Returns**

| Type | Description |
| --- | --- |
| [struct OH_Huks_Result](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hukstypeapi-oh-huks-result) | Possible error codes (**errorCode**): **OH_HUKS_SUCCESS 0**: Operation successful. **OH_HUKS_ERR_CODE_ILLEGAL_ARGUMENT 401**: The **handle** or **paramSet** parameter is invalid. **OH_HUKS_ERR_CODE_MISSING_CRYPTO_ALG_ARGUMENT 12000002**: Failed to obtain the key parameter. **OH_HUKS_ERR_CODE_INVALID_CRYPTO_ALG_ARGUMENT 12000003**: The key parameter is invalid. **OH_HUKS_ERR_CODE_COMMUNICATION_FAIL 12000005**: IPC communication failed. **OH_HUKS_ERR_CODE_ITEM_NOT_EXIST 12000011**: The key file or the handle does not exist. **OH_HUKS_ERR_CODE_INTERNAL_ERROR 12000012**: The device environment or input parameters are abnormal. **OH_HUKS_ERR_CODE_CREDENTIAL_NOT_EXIST 12000013**: The certificate does not exist. **OH_HUKS_ERR_CODE_INSUFFICIENT_MEMORY 12000014**: Insufficient memory. **OH_HUKS_ERR_CODE_INVALID_ARGUMENT 12000018**: The group name specified by accessing the group tag is invalid. (This error code is added in API version 23.) **OH_HUKS_ERR_CODE_EXTERNAL_MODULE 12000020**: The provider or UKey internal execution fails. (This error code is added in API version 22.) **OH_HUKS_ERR_CODE_BUSY 12000024**: The resource in the provider or UKey is being used. (This error code is added in API version 22.) |

**Reference**

[OH_Huks_InitSession](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-huks-api-h#oh_huks_initsession)

[OH_Huks_UpdateSession](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-huks-api-h#oh_huks_updatesession)

[OH_Huks_FinishSession](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-huks-api-h#oh_huks_finishsession)

#### OH_Huks_ListAliases()

```
struct OH_Huks_Result OH_Huks_ListAliases(const struct OH_Huks_ParamSet *paramSet, struct OH_Huks_KeyAliasSet **outData)
```

**Description**

Obtains the key alias set.

**Since**: 20

**Parameters**

| Name | Description |
| --- | --- |
| [const struct OH_Huks_ParamSet](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hukstypeapi-oh-huks-paramset) *paramSet | Pointer to the parameter set for obtaining the key alias set. By default, this parameter is a null pointer. |
| [struct OH_Huks_KeyAliasSet](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hukstypeapi-oh-huks-keyaliasset) **outData | Double pointer to the obtained key alias set. After the key alias set is used, you need to use [OH_Huks_FreeKeyAliasSet](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-huks-param-h#oh_huks_freekeyaliasset) to release the memory allocated by the system. |

**Returns**

| Type | Description |
| --- | --- |
| [struct OH_Huks_Result](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hukstypeapi-oh-huks-result) | Possible error codes (**errorCode**): **OH_HUKS_SUCCESS 0**: Operation successful. **OH_HUKS_ERR_CODE_ILLEGAL_ARGUMENT 401**: The **paramSet** or **outData** parameter is invalid. **OH_HUKS_ERR_CODE_COMMUNICATION_FAIL 12000005**: IPC communication failed. **OH_HUKS_ERR_CODE_INTERNAL_ERROR 12000012**: The device environment or input parameters are abnormal. **OH_HUKS_ERR_CODE_INSUFFICIENT_MEMORY 12000014**: Insufficient memory. **OH_HUKS_ERR_CODE_INVALID_ARGUMENT 12000018**: The group name specified by accessing the group tag is invalid. (This error code is added in API version 23.) |

#### OH_Huks_WrapKey()

```
struct OH_Huks_Result OH_Huks_WrapKey(const struct OH_Huks_Blob *keyAlias, const struct OH_Huks_ParamSet *paramSet, struct OH_Huks_Blob *wrappedKey)
```

**Description**

Exports a wrapped key.

**Since**: 20

**Parameters**

| Name | Description |
| --- | --- |
| [const struct OH_Huks_Blob](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hukstypeapi-oh-huks-blob) *keyAlias | Pointer to the alias of the key to export. |
| [const struct OH_Huks_ParamSet](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hukstypeapi-oh-huks-paramset) *paramSet | Pointer to the parameter set for encrypting the exported key. |
| [struct OH_Huks_Blob](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hukstypeapi-oh-huks-blob) *wrappedKey | Pointer to the wrapped key to export. |

**Returns**

| Type | Description |
| --- | --- |
| [struct OH_Huks_Result](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hukstypeapi-oh-huks-result) | Possible error codes (**errorCode**): **OH_HUKS_SUCCESS 0**: Operation successful. **OH_HUKS_ERR_CODE_NOT_SUPPORTED_API 801**: The API is not supported. **OH_HUKS_ERR_CODE_FILE_OPERATION_FAIL 12000004**: Failed to delete or write the file. **OH_HUKS_ERR_CODE_COMMUNICATION_FAIL 12000005**: IPC communication failed. **OH_HUKS_ERR_CODE_ITEM_NOT_EXIST 12000011**: The key file does not exist. **OH_HUKS_ERR_CODE_INTERNAL_ERROR 12000012**: The device environment or input parameters are abnormal. **OH_HUKS_ERR_CODE_INSUFFICIENT_MEMORY 12000014**: Insufficient memory. **OH_HUKS_ERR_CODE_INVALID_ARGUMENT 12000018**: The key alias, parameter set, or wrapped key is invalid. |

#### OH_Huks_UnwrapKey()

```
struct OH_Huks_Result OH_Huks_UnwrapKey(const struct OH_Huks_Blob *keyAlias, const struct OH_Huks_ParamSet *paramSet, struct OH_Huks_Blob *wrappedKey)
```

**Description**

Imports a wrapped key.

**Since**: 20

**Parameters**

| Name | Description |
| --- | --- |
| [const struct OH_Huks_Blob](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hukstypeapi-oh-huks-blob) *keyAlias | Pointer to the alias of the key to import. The alias must be unique in the service process. Otherwise, the key will be overwritten. |
| [const struct OH_Huks_ParamSet](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hukstypeapi-oh-huks-paramset) *paramSet | Pointer to the parameter set for encrypting the imported key. |
| [struct OH_Huks_Blob](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hukstypeapi-oh-huks-blob) *wrappedKey | Pointer to the wrapped key to import. |

**Returns**

| Type | Description |
| --- | --- |
| [struct OH_Huks_Result](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hukstypeapi-oh-huks-result) | Possible error codes (**errorCode**): **OH_HUKS_SUCCESS 0**: Operation successful. **OH_HUKS_ERR_CODE_NOT_SUPPORTED_API 801**: The API is not supported. **OH_HUKS_ERR_CODE_FILE_OPERATION_FAIL 12000004**: Failed to delete or write the file. **OH_HUKS_ERR_CODE_COMMUNICATION_FAIL 12000005**: IPC communication failed. **OH_HUKS_ERR_CODE_INTERNAL_ERROR 12000012**: The device environment or input parameters are abnormal. **OH_HUKS_ERR_CODE_INSUFFICIENT_MEMORY 12000014**: Insufficient memory. **OH_HUKS_ERR_CODE_CALL_SERVICE_FAILED 12000015**: Failed to connect to the user IAM. **OH_HUKS_ERR_CODE_INVALID_ARGUMENT 12000018**: The key alias, parameter set, or wrapped key is invalid. |

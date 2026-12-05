---
title: "crypto_kdf.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-crypto-kdf-h
fileName: capi-crypto-kdf-h
lang: en
section: "Guides and API references > API references > System > Security > Crypto Architecture Kit > C APIs > Header Files"
updated: "2026-12-02 12:02:28"
---
# crypto_kdf.h

#### Overview

Defines key derivation function (KDF) APIs.

**Header file**: <CryptoArchitectureKit/crypto_kdf.h>

**Library**: libohcrypto.so

**System capability**: SystemCapability.Security.CryptoFramework

**Since**: 20

**Related module**: [CryptoKdfApi](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-cryptokdfapi)

#### Summary

#### Structs

| Name | typedef Keyword | Description |
| --- | --- | --- |
| [OH_CryptoKdf](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-cryptokdfapi-oh-cryptokdf) | OH_CryptoKdf | Defines a KDF struct, which indicates the KDF context. |
| [OH_CryptoKdfParams](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-cryptokdfapi-oh-cryptokdfparams) | OH_CryptoKdfParams | Defines a KDF parameter struct, which indicates the KDF parameters. |

#### Enums

| Name | typedef Keyword | Description |
| --- | --- | --- |
| [CryptoKdf_ParamType](#cryptokdf_paramtype) | CryptoKdf_ParamType | Enumerates KDF parameter types. |

#### Functions

| Name | Description |
| --- | --- |
| [OH_Crypto_ErrCode OH_CryptoKdfParams_Create(const char *algoName, OH_CryptoKdfParams **params)](#oh_cryptokdfparams_create) | Creates KDF parameters. Note: The created resource must be destroyed by calling [OH_CryptoKdfParams_Destroy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-crypto-kdf-h#oh_cryptokdfparams_destroy). |
| [OH_Crypto_ErrCode OH_CryptoKdfParams_SetParam(OH_CryptoKdfParams *params, CryptoKdf_ParamType type, Crypto_DataBlob *value)](#oh_cryptokdfparams_setparam) | Sets KDF parameters. |
| [void OH_CryptoKdfParams_Destroy(OH_CryptoKdfParams *params)](#oh_cryptokdfparams_destroy) | Destroys KDF parameters. |
| [OH_Crypto_ErrCode OH_CryptoKdf_Create(const char *algoName, OH_CryptoKdf **ctx)](#oh_cryptokdf_create) | Creates a KDF context based on the given algorithm name. Note: The created resource must be destroyed by calling [OH_CryptoKdf_Destroy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-crypto-kdf-h#oh_cryptokdf_destroy). |
| [OH_Crypto_ErrCode OH_CryptoKdf_Derive(OH_CryptoKdf *ctx, const OH_CryptoKdfParams *params, int keyLen, Crypto_DataBlob *key)](#oh_cryptokdf_derive) | Derives a key. Note: After the use is complete, the memory for storing the **key** parameter must be released by calling [OH_Crypto_FreeDataBlob](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-crypto-common-h#oh_crypto_freedatablob). |
| [void OH_CryptoKdf_Destroy(OH_CryptoKdf *ctx)](#oh_cryptokdf_destroy) | Destroys the KDF context. |

#### Enum Description

#### CryptoKdf_ParamType

```
enum CryptoKdf_ParamType
```

**Description**

Enumerates KDF parameter types.

**Since**: 20

| Enum Item | Description |
| --- | --- |
| CRYPTO_KDF_KEY_DATABLOB = 0 | Key or password of the KDF. |
| CRYPTO_KDF_SALT_DATABLOB = 1 | Salt value of the KDF. |
| CRYPTO_KDF_INFO_DATABLOB = 2 | Information of the KDF. |
| CRYPTO_KDF_ITER_COUNT_INT = 3 | Iteration count of PBKDF2. |
| CRYPTO_KDF_SCRYPT_N_UINT64 = 4 | Parameter **n** of the SCRYPT KDF. |
| CRYPTO_KDF_SCRYPT_R_UINT64 = 5 | Parameter **r** of the SCRYPT KDF. |
| CRYPTO_KDF_SCRYPT_P_UINT64 = 6 | Parameter **p** of the SCRYPT KDF. |
| CRYPTO_KDF_SCRYPT_MAX_MEM_UINT64 = 7 | Maximum memory parameter of the SCRYPT KDF. |

#### Function Description

#### OH_CryptoKdfParams_Create()

```
OH_Crypto_ErrCode OH_CryptoKdfParams_Create(const char *algoName, OH_CryptoKdfParams **params)
```

**Description**

Creates KDF parameters.

Note: The created resource must be destroyed by calling [OH_CryptoKdfParams_Destroy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-crypto-kdf-h#oh_cryptokdfparams_destroy).

**Since**: 20

**Parameters**

| Name | Description |
| --- | --- |
| const char *algoName | [in] KDF algorithm name, which cannot be null. The options are as follows: - Since API version 20, "HKDF", "PBKDF2", and "SCRYPT" are supported. - Since API version 22, "X963KDF" is supported. |
| [OH_CryptoKdfParams](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-cryptokdfapi-oh-cryptokdfparams) **params | Output parameter, indicating a pointer to the KDF parameter. The value of **params** cannot be null, but the value of ***params** must be null. |

**Returns**

| Type | Description |
| --- | --- |
| [OH_Crypto_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-crypto-common-h#oh_crypto_errcode) | **CRYPTO_SUCCESS**: The operation is successful. **CRYPTO_PARAMETER_CHECK_FAILED**: The value of **algoName** or **params** is null, or **algoName** is not a supported KDF type. **CRYPTO_NOT_SUPPORTED**: The operation or algorithm is not supported. **CRYPTO_MEMORY_ERROR**: Memory allocation fails. **CRYPTO_OPERTION_ERROR**: The cryptographic operation fails. |

**Reference**

[OH_CryptoKdfParams_SetParam](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-crypto-kdf-h#oh_cryptokdfparams_setparam) for setting KDF parameters.

#### OH_CryptoKdfParams_SetParam()

```
OH_Crypto_ErrCode OH_CryptoKdfParams_SetParam(OH_CryptoKdfParams *params, CryptoKdf_ParamType type, Crypto_DataBlob *value)
```

**Description**

Sets KDF parameters.

**Since**: 20

**Parameters**

| Name | Description |
| --- | --- |
| [OH_CryptoKdfParams](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-cryptokdfapi-oh-cryptokdfparams) *params | Input parameter, indicating KDF parameters. The value cannot be null. |
| [CryptoKdf_ParamType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-crypto-kdf-h#cryptokdf_paramtype) type | Input parameter, indicating the KDF parameter type. |
| [Crypto_DataBlob](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-cryptocommonapi-crypto-datablob) *value | Input parameter, indicating the KDF parameter value. This API performs deep copy of the data in **value**. The caller can immediately release **value** after the API returns a result. The value cannot be null. |

**Returns**

| Type | Description |
| --- | --- |
| [OH_Crypto_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-crypto-common-h#oh_crypto_errcode) | **CRYPTO_SUCCESS**: The operation is successful. **CRYPTO_PARAMETER_CHECK_FAILED**: The value of **params** or **value** is null, **data** in **value** is null, or **type** is invalid for the KDF algorithm. **CRYPTO_NOT_SUPPORTED**: The operation or algorithm is not supported. **CRYPTO_MEMORY_ERROR**: Memory allocation for the parameter copy fails. **CRYPTO_OPERTION_ERROR**: The cryptographic operation fails. |

#### OH_CryptoKdfParams_Destroy()

```
void OH_CryptoKdfParams_Destroy(OH_CryptoKdfParams *params)
```

**Description**

Destroys KDF parameters.

**Since**: 20

**Parameters**

| Name | Description |
| --- | --- |
| [OH_CryptoKdfParams](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-cryptokdfapi-oh-cryptokdfparams) *params | Input parameter, indicating KDF parameters. |

#### OH_CryptoKdf_Create()

```
OH_Crypto_ErrCode OH_CryptoKdf_Create(const char *algoName, OH_CryptoKdf **ctx)
```

**Description**

Creates a KDF context based on the given algorithm name.

Note: The created resource must be destroyed by calling [OH_CryptoKdf_Destroy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-crypto-kdf-h#oh_cryptokdf_destroy).

**Since**: 20

**Parameters**

| Name | Description |
| --- | --- |
| const char *algoName | [in] KDF algorithm name. It cannot be NULL. The format is "KDF type \| digest algorithm", with the following values: - Supported since API version 20: "PBKDF2\|SHA1", "PBKDF2\|SHA224", "PBKDF2\|SHA256", "PBKDF2\|SHA384", "PBKDF2\|SHA512", "PBKDF2\|SM3". Supported since API version 26.0.0: "PBKDF2\|SHA3-256", "PBKDF2\|SHA3-384", "PBKDF2\|SHA3-512". - Supported since API version 20: "HKDF\|SHA1", "HKDF\|SHA224", "HKDF\|SHA256", "HKDF\|SHA384", "HKDF\|SHA512", "HKDF\|SM3". HKDF supports an optional third parameter to specify the mode: "EXTRACT_AND_EXPAND" (default), "EXTRACT_ONLY", "EXPAND_ONLY". Example: "HKDF\|SHA256\|EXTRACT_ONLY". Supported since API version 26.0.0: "HKDF\|SHA3-256", "HKDF\|SHA3-384", "HKDF\|SHA3-512". - Supported since API version 20: "SCRYPT". - Supported since API version 22: "X963KDF\|SHA1", "X963KDF\|SHA224", "X963KDF\|SHA256", "X963KDF\|SHA384", "X963KDF\|SHA512". Supported since API version 26.0.0: "X963KDF\|SHA3-256", "X963KDF\|SHA3-384", "X963KDF\|SHA3-512". |
| [OH_CryptoKdf](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-cryptokdfapi-oh-cryptokdf) **ctx | Output parameter, indicating a pointer to the KDF context. The value of **ctx** cannot be null, but the value of ***ctx** must be null. |

**Returns**

| Type | Description |
| --- | --- |
| [OH_Crypto_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-crypto-common-h#oh_crypto_errcode) | **CRYPTO_SUCCESS**: The operation is successful. **CRYPTO_PARAMETER_CHECK_FAILED**: **algoName** or **ctx** is **NULL**. **CRYPTO_NOT_SUPPORTED**: The algorithm is not supported. **CRYPTO_MEMORY_ERROR**: Memory allocation fails. **CRYPTO_OPERTION_ERROR**: The cryptographic operation fails. |

**Reference**

[OH_CryptoKdf_Derive](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-crypto-kdf-h#oh_cryptokdf_derive) for deriving a key.

#### OH_CryptoKdf_Derive()

```
OH_Crypto_ErrCode OH_CryptoKdf_Derive(OH_CryptoKdf *ctx, const OH_CryptoKdfParams *params, int keyLen, Crypto_DataBlob *key)
```

**Description**

Derives a key.

Note: After the use is complete, the memory for storing the **key** parameter must be released by calling [OH_Crypto_FreeDataBlob](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-crypto-common-h#oh_crypto_freedatablob).

**Since**: 20

**Parameters**

| Name | Description |
| --- | --- |
| [OH_CryptoKdf](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-cryptokdfapi-oh-cryptokdf) *ctx | Input parameter, indicating the KDF context. The value cannot be null. |
| [const OH_CryptoKdfParams](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-cryptokdfapi-oh-cryptokdfparams) *params | Input parameter, indicating KDF parameters. The value cannot be null. |
| int keyLen | Input parameter, indicating the length of the derived key, in bytes. |
| [Crypto_DataBlob](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-cryptocommonapi-crypto-datablob) *key | Output parameter, indicating a pointer to the **Crypto_DataBlob** struct used to store the derived key. The value cannot be null. Before calling this method, initialize **key** to 0. Do not set the **data** field of **key**. |

**Returns**

| Type | Description |
| --- | --- |
| [OH_Crypto_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-crypto-common-h#oh_crypto_errcode) | **CRYPTO_SUCCESS**: The operation is successful. **CRYPTO_PARAMETER_CHECK_FAILED**: **ctx**, **params**, or **key** is null, **keyLen** is less than or equal to 0, or a mandatory parameter (such as the HKDF key, Scrypt password, or salt value) is missing. **CRYPTO_NOT_SUPPORTED**: The algorithm is not supported. **CRYPTO_MEMORY_ERROR**: Memory allocation fails. **CRYPTO_OPERTION_ERROR**: Key derivation fails. |

#### OH_CryptoKdf_Destroy()

```
void OH_CryptoKdf_Destroy(OH_CryptoKdf *ctx)
```

**Description**

Destroys the KDF context.

**Since**: 20

**Parameters**

| Name | Description |
| --- | --- |
| [OH_CryptoKdf](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-cryptokdfapi-oh-cryptokdf) *ctx | Input parameter, indicating the KDF context. |

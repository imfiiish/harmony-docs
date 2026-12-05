---
title: "crypto_sym_cipher.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-crypto-sym-cipher-h
fileName: capi-crypto-sym-cipher-h
lang: en
section: "Guides and API references > API references > System > Security > Crypto Architecture Kit > C APIs > Header Files"
updated: "2026-12-02 12:02:40"
---
# crypto_sym_cipher.h

#### Overview

Defines APIs for symmetric encryption and decryption.

**Header file**: <CryptoArchitectureKit/crypto_sym_cipher.h>

**Library**: libohcrypto.so

**System capability**: SystemCapability.Security.CryptoFramework

**Since**: 12

**Related module**: [CryptoSymCipherApi](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-cryptosymcipherapi)

#### Summary

#### Structs

| Name | typedef Keyword | Description |
| --- | --- | --- |
| [OH_CryptoSymCipher](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-cryptosymcipherapi-oh-cryptosymcipher) | OH_CryptoSymCipher | Defines a symmetric cipher struct, indicating the symmetric cipher context. |
| [OH_CryptoSymCipherParams](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-cryptosymcipherapi-oh-cryptosymcipherparams) | OH_CryptoSymCipherParams | Defines a symmetric cipher parameter struct, indicating the symmetric cipher parameters. |

#### Enums

| Name | typedef Keyword | Description |
| --- | --- | --- |
| [CryptoSymCipher_ParamsType](#cryptosymcipher_paramstype) | CryptoSymCipher_ParamsType | Enumerates the types of cipher parameters. |

#### Functions

| Name | Description |
| --- | --- |
| [OH_Crypto_ErrCode OH_CryptoSymCipherParams_Create(OH_CryptoSymCipherParams **params)](#oh_cryptosymcipherparams_create) | Creates symmetric cipher parameters. Note: The created resource must be destroyed by calling [OH_CryptoSymCipherParams_Destroy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-crypto-sym-cipher-h#oh_cryptosymcipherparams_destroy). |
| [OH_Crypto_ErrCode OH_CryptoSymCipherParams_SetParam(OH_CryptoSymCipherParams *params, CryptoSymCipher_ParamsType paramsType, Crypto_DataBlob *value)](#oh_cryptosymcipherparams_setparam) | Sets cipher parameters. |
| [void OH_CryptoSymCipherParams_Destroy(OH_CryptoSymCipherParams *params)](#oh_cryptosymcipherparams_destroy) | Destroys cipher parameters. |
| [OH_Crypto_ErrCode OH_CryptoSymCipher_Create(const char *algoName, OH_CryptoSymCipher **ctx)](#oh_cryptosymcipher_create) | Creates a symmetric key cipher context based on the given algorithm name. Note: The created resource must be destroyed by calling [OH_CryptoSymCipher_Destroy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-crypto-sym-cipher-h#oh_cryptosymcipher_destroy). |
| [OH_Crypto_ErrCode OH_CryptoSymCipher_Init(OH_CryptoSymCipher *ctx, Crypto_CipherMode mod, OH_CryptoSymKey *key, OH_CryptoSymCipherParams *params)](#oh_cryptosymcipher_init) | Initializes the encryption or decryption operation using the given cipher mode, key, and parameters. |
| [OH_Crypto_ErrCode OH_CryptoSymCipher_Update(OH_CryptoSymCipher *ctx, Crypto_DataBlob *in, Crypto_DataBlob *out)](#oh_cryptosymcipher_update) | Updates the encryption or decryption data and outputs the encrypted or decrypted data. Note: After the use is complete, the memory for storing the **out** parameter must be released by calling [OH_Crypto_FreeDataBlob](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-crypto-common-h#oh_crypto_freedatablob). |
| [OH_Crypto_ErrCode OH_CryptoSymCipher_Final(OH_CryptoSymCipher *ctx, Crypto_DataBlob *in, Crypto_DataBlob *out)](#oh_cryptosymcipher_final) | Finalizes the cipher operation and output the final result. Note: After the use is complete, the memory for storing the **out** parameter must be released by calling [OH_Crypto_FreeDataBlob](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-crypto-common-h#oh_crypto_freedatablob). |
| [const char *OH_CryptoSymCipher_GetAlgoName(OH_CryptoSymCipher *ctx)](#oh_cryptosymcipher_getalgoname) | Obtains the symmetric encryption/decryption algorithm. |
| [void OH_CryptoSymCipher_Destroy(OH_CryptoSymCipher *ctx)](#oh_cryptosymcipher_destroy) | Destroys the symmetric cipher context. |

#### Enum Description

#### CryptoSymCipher_ParamsType

```
enum CryptoSymCipher_ParamsType
```

**Description**

Enumerates the types of cipher parameters.

**Since**: 12

| Enum Item | Description |
| --- | --- |
| CRYPTO_IV_DATABLOB = 100 | Initialization vector (IV) parameter. |
| CRYPTO_AAD_DATABLOB = 101 | Additional authentication data (AAD) in AEAD mode, such as GCM and CCM. |
| CRYPTO_TAG_DATABLOB = 102 | Authentication tag in AEAD mode, such as GCM and CCM, used for data integrity check. |

#### Function Description

#### OH_CryptoSymCipherParams_Create()

```
OH_Crypto_ErrCode OH_CryptoSymCipherParams_Create(OH_CryptoSymCipherParams **params)
```

**Description**

Creates symmetric cipher parameters.

Note: The created resource must be destroyed by calling [OH_CryptoSymCipherParams_Destroy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-crypto-sym-cipher-h#oh_cryptosymcipherparams_destroy).

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OH_CryptoSymCipherParams](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-cryptosymcipherapi-oh-cryptosymcipherparams) **params | Output parameter, indicating a pointer to the ciphering parameter. The value of **params** cannot be null, but the value of ***params** must be null. |

**Returns**

| Type | Description |
| --- | --- |
| [OH_Crypto_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-crypto-common-h#oh_crypto_errcode) | **CRYPTO_SUCCESS**: The operation is successful. **CRYPTO_INVALID_PARAMS**: **params** is null. **CRYPTO_NOT_SUPPORTED**: The operation or algorithm is not supported. **CRYPTO_MEMORY_ERROR**: The memory operation fails. **CRYPTO_OPERTION_ERROR**: The cipher operation fails. |

**Reference**

[OH_CryptoSymCipherParams_SetParam](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-crypto-sym-cipher-h#oh_cryptosymcipherparams_setparam) for setting cipher parameters.

#### OH_CryptoSymCipherParams_SetParam()

```
OH_Crypto_ErrCode OH_CryptoSymCipherParams_SetParam(OH_CryptoSymCipherParams *params, CryptoSymCipher_ParamsType paramsType, Crypto_DataBlob *value)
```

**Description**

Sets cipher parameters.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OH_CryptoSymCipherParams](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-cryptosymcipherapi-oh-cryptosymcipherparams) *params | Input parameter, indicating cipher parameters. The value cannot be null. |
| [CryptoSymCipher_ParamsType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-crypto-sym-cipher-h#cryptosymcipher_paramstype) paramsType | Input parameter, indicating the type of the cipher parameter to be set. |
| [Crypto_DataBlob](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-cryptocommonapi-crypto-datablob) *value | Input parameter, indicating the parameter value. This API performs shallow copy and does not copy the data in **value**. The caller must ensure that the memory to which **value** points remains valid before the [OH_CryptoSymCipher_Init](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-crypto-sym-cipher-h#oh_cryptosymcipher_init) call is complete. The value cannot be null. |

**Returns**

| Type | Description |
| --- | --- |
| [OH_Crypto_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-crypto-common-h#oh_crypto_errcode) | **CRYPTO_SUCCESS**: The operation is successful. **CRYPTO_INVALID_PARAMS**: **params** or **value** is null, or **paramsType** cannot be identified. **CRYPTO_NOT_SUPPORTED**: The operation or algorithm is not supported. **CRYPTO_MEMORY_ERROR**: The memory operation fails. **CRYPTO_OPERTION_ERROR**: The cipher operation fails. |

#### OH_CryptoSymCipherParams_Destroy()

```
void OH_CryptoSymCipherParams_Destroy(OH_CryptoSymCipherParams *params)
```

**Description**

Destroys cipher parameters.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OH_CryptoSymCipherParams](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-cryptosymcipherapi-oh-cryptosymcipherparams) *params | Input parameter, indicating cipher parameters. |

#### OH_CryptoSymCipher_Create()

```
OH_Crypto_ErrCode OH_CryptoSymCipher_Create(const char *algoName, OH_CryptoSymCipher **ctx)
```

**Description**

Creates a symmetric key cipher context based on the given algorithm name.

Note: The created resource must be destroyed by calling [OH_CryptoSymCipher_Destroy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-crypto-sym-cipher-h#oh_cryptosymcipher_destroy).

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| const char *algoName | [in] Symmetric encryption and decryption algorithm name, which cannot be NULL. The format is "algorithm \| mode \| padding", with each part separated by "\|". The algorithms include AES128, AES192, AES256, SM4_128, 3DES192, DES64, ChaCha20, RC2, Blowfish, and CAST. The modes include ECB, CBC, CTR, OFB, CFB, CFB1, CFB8, CFB64, CFB128, GCM, CCM, XTS, and Poly1305. The paddings include NoPadding, PKCS5, and PKCS7. The supported algorithms are as follows: - Starting from API version 12, the AES series is supported: AES128, AES192, and AES256 algorithms, with ECB, CBC, CTR, OFB, CFB, GCM, and CCM modes, and NoPadding and PKCS7 paddings. Examples: "AES128\|GCM", "AES256\|CBC\|PKCS7". - Starting from API version 12, the 3DES series is supported: the 3DES192 algorithm, with ECB, CBC, OFB, and CFB modes, and NoPadding, PKCS5, and PKCS7 paddings. Example: "3DES192\|CBC\|PKCS5". - Starting from API version 12, the SM4 series is supported: the SM4_128 algorithm, with ECB, CBC, CTR, OFB, CFB, CFB128, and GCM modes, and NoPadding and PKCS7 paddings. Examples: "SM4_128\|CBC\|PKCS7", "SM4_128\|GCM\|NoPadding". - Starting from API version 20, the DES series is supported: the DES64 algorithm, with ECB, CBC, OFB, and CFB modes, and NoPadding, PKCS5, and PKCS7 paddings. Example: "DES64\|CBC\|PKCS5". - Starting from API version 22, the AES128_WRAP, AES192_WRAP, and AES256_WRAP algorithms are supported. Examples: "AES128_WRAP", "AES192_WRAP", "AES256_WRAP". - Starting from API version 22, "ChaCha20" and "ChaCha20\|Poly1305" are supported. Examples: "ChaCha20\|Poly1305", "ChaCha20". - Starting from API version 26.0.0, the AES algorithm with the XTS mode is supported. Examples: "AES128\|XTS", "AES256\|XTS". Note: AES192 is unsupported. - Starting from API version 26.0.0, the RC2 algorithm is supported, with ECB, CBC, OFB, and CFB modes, and NoPadding, PKCS5, and PKCS7 paddings. Example: "RC2\|CBC\|PKCS5". - Starting from API version 26.0.0, "RC4" is supported. Example: "RC4". - Starting from API version 26.0.0, the Blowfish algorithm is supported, with ECB, CBC, OFB, and CFB modes, and NoPadding, PKCS5, and PKCS7 paddings. Example: "Blowfish\|CBC\|PKCS5". - Starting from API version 26.0.0, the CAST algorithm is supported, with ECB, CBC, OFB, and CFB modes, and NoPadding, PKCS5, and PKCS7 paddings. Example: "CAST\|CBC\|PKCS5". Padding description: - The ECB and CBC modes involve padding: when the plaintext length is not an integer multiple of the algorithm block size, PKCS5 or PKCS7 padding must be used; when NoPadding is used, the input data length must be an integer multiple of the algorithm block size (16 bytes for AES and SM4, and 8 bytes for DES, 3DES, RC2, Blowfish, and CAST). - The CTR, OFB, CFB, CFB1, CFB8, CFB64, CFB128, GCM, and CCM modes convert the block cipher into a stream mode, and padding is not required; any specified padding is processed as NoPadding. - The XTS mode does not involve padding, and the padding field is not required; any specified padding is processed as NoPadding. - ChaCha20 is a stream cipher algorithm, and the padding field is not required; any specified padding is processed as NoPadding. |
| [OH_CryptoSymCipher](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-cryptosymcipherapi-oh-cryptosymcipher) **ctx | Output parameter, indicating a pointer to the symmetric cipher context. The value of **ctx** cannot be null, but the value of ***ctx** must be null. |

**Returns**

| Type | Description |
| --- | --- |
| [OH_Crypto_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-crypto-common-h#oh_crypto_errcode) | **CRYPTO_SUCCESS**: The operation is successful. **CRYPTO_INVALID_PARAMS**: The value of **ctx** or **algoName** is null. **CRYPTO_NOT_SUPPORTED**: The algorithm is not supported. **CRYPTO_MEMORY_ERROR**: Memory allocation fails. **CRYPTO_PARAMETER_CHECK_FAILED**: The parameter is invalid. Applicable versions: 20+ **CRYPTO_OPERTION_ERROR**: The cipher operation fails. |

**Reference**

[OH_CryptoSymCipher_Init](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-crypto-sym-cipher-h#oh_cryptosymcipher_init) for initializing the encryption or decryption operation using the given cipher mode, key, and parameters.

#### OH_CryptoSymCipher_Init()

```
OH_Crypto_ErrCode OH_CryptoSymCipher_Init(OH_CryptoSymCipher *ctx, Crypto_CipherMode mod, OH_CryptoSymKey *key, OH_CryptoSymCipherParams *params)
```

**Description**

Initializes the encryption or decryption operation using the given cipher mode, key, and parameters.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OH_CryptoSymCipher](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-cryptosymcipherapi-oh-cryptosymcipher) *ctx | Input parameter, indicating the symmetric cipher context. The value cannot be null. |
| [Crypto_CipherMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-crypto-common-h#crypto_ciphermode) mod | Input parameter, indicating the cipher mode, which can be encryption or decryption. |
| [OH_CryptoSymKey](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-cryptosymkeyapi-oh-cryptosymkey) *key | Input parameter, indicating a symmetric key. The value cannot be null. |
| [OH_CryptoSymCipherParams](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-cryptosymcipherapi-oh-cryptosymcipherparams) *params | Input parameter, indicating an algorithm parameter, for example, **IV**. In ECB mode, the value must be null. In other modes, the value cannot be null. |

**Returns**

| Type | Description |
| --- | --- |
| [OH_Crypto_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-crypto-common-h#oh_crypto_errcode) | **CRYPTO_SUCCESS**: The operation is successful. **CRYPTO_INVALID_PARAMS**: **ctx** or **key** is null, or the IV is missing or has an incorrect length in non-ECB mode. **CRYPTO_NOT_SUPPORTED**: The operation is not supported. **CRYPTO_MEMORY_ERROR**: Memory allocation fails. **CRYPTO_PARAMETER_CHECK_FAILED**: The parameter is invalid. Applicable versions: 20+ **CRYPTO_OPERTION_ERROR**: The cipher operation initialization fails. Possible causes: The key length does not match the algorithm. |

**Reference**

[OH_CryptoSymCipher_Update](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-crypto-sym-cipher-h#oh_cryptosymcipher_update) for updating the encryption or decryption data and outputting the encrypted or decrypted data.

[OH_CryptoSymCipher_Final](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-crypto-sym-cipher-h#oh_cryptosymcipher_final) finalizing the cipher operation and outputting the final result.

#### OH_CryptoSymCipher_Update()

```
OH_Crypto_ErrCode OH_CryptoSymCipher_Update(OH_CryptoSymCipher *ctx, Crypto_DataBlob *in, Crypto_DataBlob *out)
```

**Description**

Updates the encryption or decryption data and outputs the encrypted or decrypted data.

Note: After the use is complete, the memory for storing the **out** parameter must be released by calling [OH_Crypto_FreeDataBlob](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-crypto-common-h#oh_crypto_freedatablob).

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OH_CryptoSymCipher](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-cryptosymcipherapi-oh-cryptosymcipher) *ctx | Input parameter, indicating the symmetric cipher context. The value cannot be null. |
| [Crypto_DataBlob](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-cryptocommonapi-crypto-datablob) *in | Input parameter, indicating the data to be encrypted or decrypted. The value cannot be null. |
| [Crypto_DataBlob](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-cryptocommonapi-crypto-datablob) *out | Output parameter, indicating a pointer to the **Crypto_DataBlob** struct used to store the updated data. The value cannot be null. Before calling this method, initialize **out** to 0. Do not set the **data** field of **out**. |

**Returns**

| Type | Description |
| --- | --- |
| [OH_Crypto_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-crypto-common-h#oh_crypto_errcode) | **CRYPTO_SUCCESS**: The operation is successful. **CRYPTO_INVALID_PARAMS**: **ctx**, **in**, or **out** is null. **CRYPTO_NOT_SUPPORTED**: The operation or algorithm is not supported. **CRYPTO_MEMORY_ERROR**: The memory operation fails. **CRYPTO_PARAMETER_CHECK_FAILED**: The parameter is invalid. Applicable versions: 20+ **CRYPTO_OPERTION_ERROR**: The cipher operation update fails. |

**Reference**

[OH_CryptoSymCipher_Final](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-crypto-sym-cipher-h#oh_cryptosymcipher_final) finalizing the cipher operation and outputting the final result.

#### OH_CryptoSymCipher_Final()

```
OH_Crypto_ErrCode OH_CryptoSymCipher_Final(OH_CryptoSymCipher *ctx, Crypto_DataBlob *in, Crypto_DataBlob *out)
```

**Description**

Finalizes the cipher operation and output the final result.

Note: After the use is complete, the memory for storing the **out** parameter must be released by calling [OH_Crypto_FreeDataBlob](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-crypto-common-h#oh_crypto_freedatablob).

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OH_CryptoSymCipher](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-cryptosymcipherapi-oh-cryptosymcipher) *ctx | Input parameter, indicating the symmetric cipher context. The value cannot be null. |
| [Crypto_DataBlob](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-cryptocommonapi-crypto-datablob) *in | Input parameter, indicating the data to be encrypted or decrypted. If all data has been updated by calling [OH_CryptoSymCipher_Update](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-crypto-sym-cipher-h#oh_cryptosymcipher_update), this parameter can be null. |
| [Crypto_DataBlob](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-cryptocommonapi-crypto-datablob) *out | Output parameter, indicating a pointer to the **Crypto_DataBlob** struct used to store the final result. The value cannot be null. Before calling this method, initialize **out** to 0. Do not set the **data** field of **out**. |

**Returns**

| Type | Description |
| --- | --- |
| [OH_Crypto_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-crypto-common-h#oh_crypto_errcode) | **CRYPTO_SUCCESS**: The operation is successful. **CRYPTO_INVALID_PARAMS**: The value of **ctx** or **out** is null. **CRYPTO_NOT_SUPPORTED**: The operation or algorithm is not supported. **CRYPTO_MEMORY_ERROR**: The memory operation fails. **CRYPTO_PARAMETER_CHECK_FAILED**: The parameter is invalid. Applicable versions: 20+ **CRYPTO_OPERTION_ERROR**: The cipher finally fails. The possible causes are as follows: The IV or key is incorrect during decryption. The AEAD (GCM/CCM) authentication tag fails to be verified (the tag, AAD, ciphertext, or key is incorrect). The length of the ciphertext is not an integer multiple of the block size during the decryption of a block cipher (such as AES-CBC/ECB). The length of the plaintext is not an integer multiple of the block size when the block cipher uses NoPadding for encryption. |

#### OH_CryptoSymCipher_GetAlgoName()

```
const char *OH_CryptoSymCipher_GetAlgoName(OH_CryptoSymCipher *ctx)
```

**Description**

Obtains the symmetric encryption/decryption algorithm.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OH_CryptoSymCipher](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-cryptosymcipherapi-oh-cryptosymcipher) *ctx | Input parameter, indicating the symmetric cipher context. The value cannot be null. |

**Returns**

| Type | Description |
| --- | --- |
| const char * | Name of the symmetric cipher encryption/decryption algorithm, which does not need to be released by the caller. This value cannot be used after the context is destroyed. |

#### OH_CryptoSymCipher_Destroy()

```
void OH_CryptoSymCipher_Destroy(OH_CryptoSymCipher *ctx)
```

**Description**

Destroys the symmetric cipher context.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OH_CryptoSymCipher](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-cryptosymcipherapi-oh-cryptosymcipher) *ctx | Input parameter, indicating the symmetric cipher context. |

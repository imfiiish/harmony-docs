---
title: "crypto_digest.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-crypto-digest-h
fileName: capi-crypto-digest-h
lang: en
section: "Guides and API references > API references > System > Security > Crypto Architecture Kit > C APIs > Header Files"
updated: "2026-12-02 12:02:27"
---
# crypto_digest.h

#### Overview

Defines APIs for MD algorithms.

**Header file**: <CryptoArchitectureKit/crypto_digest.h>

**Library**: libohcrypto.so

**System capability**: SystemCapability.Security.CryptoFramework

**Since**: 12

**Related module**: [CryptoDigestApi](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-cryptodigestapi)

#### Summary

#### Structs

| Name | typedef Keyword | Description |
| --- | --- | --- |
| [OH_CryptoDigest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-cryptodigestapi-oh-cryptodigest) | OH_CryptoDigest | Defines a struct, which indicates the digest context. |

#### Functions

| Name | Description |
| --- | --- |
| [OH_Crypto_ErrCode OH_CryptoDigest_Create(const char *algoName, OH_CryptoDigest **ctx)](#oh_cryptodigest_create) | Creates a digest context based on the given algorithm name. Note: The created resource must be destroyed by calling [OH_DigestCrypto_Destroy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-crypto-digest-h#oh_digestcrypto_destroy). |
| [OH_Crypto_ErrCode OH_CryptoDigest_Update(OH_CryptoDigest *ctx, Crypto_DataBlob *in)](#oh_cryptodigest_update) | Updates MD data. |
| [OH_Crypto_ErrCode OH_CryptoDigest_Final(OH_CryptoDigest *ctx, Crypto_DataBlob *out)](#oh_cryptodigest_final) | Finalizes the digest operation and outputs the digest result. Note: After the method is used, the memory for storing the **out** parameter must be released by calling [OH_Crypto_FreeDataBlob](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-crypto-common-h#oh_crypto_freedatablob). |
| [uint32_t OH_CryptoDigest_GetLength(OH_CryptoDigest *ctx)](#oh_cryptodigest_getlength) | Obtains the length of the digest result. |
| [const char *OH_CryptoDigest_GetAlgoName(OH_CryptoDigest *ctx)](#oh_cryptodigest_getalgoname) | Obtains the name of the algorithm used for generating the digest context. |
| [void OH_DigestCrypto_Destroy(OH_CryptoDigest *ctx)](#oh_digestcrypto_destroy) | Destroys the digest context. |

#### Function Description

#### OH_CryptoDigest_Create()

```
OH_Crypto_ErrCode OH_CryptoDigest_Create(const char *algoName, OH_CryptoDigest **ctx)
```

**Description**

Creates a digest context based on the given algorithm name.

Note: The created resource must be destroyed by calling [OH_DigestCrypto_Destroy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-crypto-digest-h#oh_digestcrypto_destroy).

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| const char *algoName | [in] Digest algorithm name, which must not be NULL. The value can be one of the following: - "SHA1", "SHA224", "SHA256", "SHA384", "SHA512", "MD5", and "SM3" are supported since API version 12. - "SHA3-256", "SHA3-384", and "SHA3-512" are supported since API version 22. |
| [OH_CryptoDigest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-cryptodigestapi-oh-cryptodigest) **ctx | Output parameter, indicating a pointer to the digest context. The value of **ctx** cannot be null, but the value of ***ctx** must be null. |

**Returns**

| Type | Description |
| --- | --- |
| [OH_Crypto_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-crypto-common-h#oh_crypto_errcode) | **CRYPTO_SUCCESS**: The operation is successful. **CRYPTO_INVALID_PARAMS**: The value of **ctx** or **algoName** is null, or **algoName** is not a valid digest algorithm name. **CRYPTO_NOT_SUPPORTED**: The operation or algorithm is not supported. **CRYPTO_MEMORY_ERROR**: Memory allocation fails. **CRYPTO_OPERTION_ERROR**: The digest operation fails. |

**Reference**

[OH_CryptoDigest_Update](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-crypto-digest-h#oh_cryptodigest_update) for updating MD data.

#### OH_CryptoDigest_Update()

```
OH_Crypto_ErrCode OH_CryptoDigest_Update(OH_CryptoDigest *ctx, Crypto_DataBlob *in)
```

**Description**

Updates MD data.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OH_CryptoDigest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-cryptodigestapi-oh-cryptodigest) *ctx | Input parameter, indicating the digest context. The value cannot be null. |
| [Crypto_DataBlob](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-cryptocommonapi-crypto-datablob) *in | Input parameter, indicating the data whose digest is to be calculated. The value cannot be null. |

**Returns**

| Type | Description |
| --- | --- |
| [OH_Crypto_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-crypto-common-h#oh_crypto_errcode) | **CRYPTO_SUCCESS**: The operation is successful. **CRYPTO_INVALID_PARAMS**: The value of **ctx** or **in** is null. **CRYPTO_NOT_SUPPORTED**: The operation or algorithm is not supported. **CRYPTO_MEMORY_ERROR**: The memory operation fails. **CRYPTO_OPERTION_ERROR**: The digest update fails. |

**See also**

[OH_CryptoDigest_Final](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-crypto-digest-h#oh_cryptodigest_final) for finalizing the digest operation and outputting the digest result.

#### OH_CryptoDigest_Final()

```
OH_Crypto_ErrCode OH_CryptoDigest_Final(OH_CryptoDigest *ctx, Crypto_DataBlob *out)
```

**Description**

Finalizes the digest operation and outputs the digest result.

Note: After the method is used, the memory for storing the **out** parameter must be released by calling [OH_Crypto_FreeDataBlob](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-crypto-common-h#oh_crypto_freedatablob).

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OH_CryptoDigest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-cryptodigestapi-oh-cryptodigest) *ctx | Input parameter, indicating the digest context. The value cannot be null. |
| [Crypto_DataBlob](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-cryptocommonapi-crypto-datablob) *out | Output parameter, indicating a pointer to the **Crypto_DataBlob** struct used to store the digest result. The value cannot be null. Before calling this method, initialize **out** to 0. Do not set the **data** field of **out**. |

**Returns**

| Type | Description |
| --- | --- |
| [OH_Crypto_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-crypto-common-h#oh_crypto_errcode) | **CRYPTO_SUCCESS**: The operation is successful. **CRYPTO_INVALID_PARAMS**: The value of **ctx** or **out** is null. **CRYPTO_NOT_SUPPORTED**: The operation or algorithm is not supported. **CRYPTO_MEMORY_ERROR**: The memory operation fails. **CRYPTO_OPERTION_ERROR**: The digest finalization fails. |

#### OH_CryptoDigest_GetLength()

```
uint32_t OH_CryptoDigest_GetLength(OH_CryptoDigest *ctx)
```

**Description**

Obtains the length of the digest result.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OH_CryptoDigest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-cryptodigestapi-oh-cryptodigest) *ctx | Input parameter, indicating the digest context. The value cannot be null. |

**Returns**

| Type | Description |
| --- | --- |
| uint32_t | Length of the digest result, in bytes. Note: If the input parameter **ctx** is null, **401** is returned. In other failure scenarios, **0** is returned. |

#### OH_CryptoDigest_GetAlgoName()

```
const char *OH_CryptoDigest_GetAlgoName(OH_CryptoDigest *ctx)
```

**Description**

Obtains the name of the algorithm used for generating the digest context.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OH_CryptoDigest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-cryptodigestapi-oh-cryptodigest) *ctx | Input parameter, indicating the digest context. The value cannot be null. |

**Returns**

| Type | Description |
| --- | --- |
| const char * | Name of the digest algorithm, which does not need to be released by the caller. This value cannot be used after the context is destroyed. |

#### OH_DigestCrypto_Destroy()

```
void OH_DigestCrypto_Destroy(OH_CryptoDigest *ctx)
```

**Description**

Destroys the digest context.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OH_CryptoDigest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-cryptodigestapi-oh-cryptodigest) *ctx | Input parameter, indicating the digest context. |

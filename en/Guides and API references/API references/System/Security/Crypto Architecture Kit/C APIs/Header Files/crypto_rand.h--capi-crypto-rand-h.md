---
title: "crypto_rand.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-crypto-rand-h
fileName: capi-crypto-rand-h
lang: en
section: "Guides and API references > API references > System > Security > Crypto Architecture Kit > C APIs > Header Files"
updated: "2026-12-02 12:02:38"
---
# crypto_rand.h

#### Overview

Defines APIs for a random number generator.

**Header file**: <CryptoArchitectureKit/crypto_rand.h>

**Library**: libohcrypto.so

**System capability**: SystemCapability.Security.CryptoFramework

**Since**: 20

**Related module**: [CryptoRandApi](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-cryptorandapi)

#### Summary

#### Structs

| Name | typedef Keyword | Description |
| --- | --- | --- |
| [OH_CryptoRand](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-cryptorandapi-oh-cryptorand) | OH_CryptoRand | Defines a struct for a random number generator, which indicates the context of the random number generator. |

#### Functions

| Name | Description |
| --- | --- |
| [OH_Crypto_ErrCode OH_CryptoRand_Create(OH_CryptoRand **ctx)](#oh_cryptorand_create) | Creates a random number generator context. Note: The created resource must be destroyed by calling [OH_CryptoRand_Destroy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-crypto-rand-h#oh_cryptorand_destroy). |
| [OH_Crypto_ErrCode OH_CryptoRand_GenerateRandom(OH_CryptoRand *ctx, int len, Crypto_DataBlob *out)](#oh_cryptorand_generaterandom) | Generates random numbers. Note: After the use is complete, the memory for storing the **out** parameter must be released by calling [OH_Crypto_FreeDataBlob](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-crypto-common-h#oh_crypto_freedatablob). |
| [const char *OH_CryptoRand_GetAlgoName(OH_CryptoRand *ctx)](#oh_cryptorand_getalgoname) | Obtains the algorithm name of the random number generator. |
| [OH_Crypto_ErrCode OH_CryptoRand_SetSeed(OH_CryptoRand *ctx, Crypto_DataBlob *seed)](#oh_cryptorand_setseed) | Sets the seed of a random number generator. |
| [OH_Crypto_ErrCode OH_CryptoRand_EnableHardwareEntropy(OH_CryptoRand *ctx)](#oh_cryptorand_enablehardwareentropy) | Enables the hardware entropy source. |
| [void OH_CryptoRand_Destroy(OH_CryptoRand *ctx)](#oh_cryptorand_destroy) | Destroys the random number generator context. |

#### Function Description

#### OH_CryptoRand_Create()

```
OH_Crypto_ErrCode OH_CryptoRand_Create(OH_CryptoRand **ctx)
```

**Description**

Creates a random number generator context.

Note: The created resource must be destroyed by calling [OH_CryptoRand_Destroy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-crypto-rand-h#oh_cryptorand_destroy).

**Since**: 20

**Parameters**

| Name | Description |
| --- | --- |
| [OH_CryptoRand](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-cryptorandapi-oh-cryptorand) **ctx | Output parameter, indicating a pointer to the random number generator context. The value of **ctx** cannot be null, but the value of ***ctx** must be null. |

**Returns**

| Type | Description |
| --- | --- |
| [OH_Crypto_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-crypto-common-h#oh_crypto_errcode) | **CRYPTO_SUCCESS**: The operation is successful. **CRYPTO_PARAMETER_CHECK_FAILED**: **ctx** is null. **CRYPTO_NOT_SUPPORTED**: The operation or algorithm is not supported. **CRYPTO_MEMORY_ERROR**: The memory operation fails. **CRYPTO_OPERTION_ERROR**: The cryptographic operation fails. |

#### OH_CryptoRand_GenerateRandom()

```
OH_Crypto_ErrCode OH_CryptoRand_GenerateRandom(OH_CryptoRand *ctx, int len, Crypto_DataBlob *out)
```

**Description**

Generates random numbers.

Note: After the use is complete, the memory for storing the **out** parameter must be released by calling [OH_Crypto_FreeDataBlob](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-crypto-common-h#oh_crypto_freedatablob).

**Since**: 20

**Parameters**

| Name | Description |
| --- | --- |
| [OH_CryptoRand](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-cryptorandapi-oh-cryptorand) *ctx | Input parameter, indicating the random number generator context. The value cannot be null. |
| int len | Input parameter, indicating the length of the random number, in bytes. |
| [Crypto_DataBlob](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-cryptocommonapi-crypto-datablob) *out | Output parameter, indicating a pointer to the **Crypto_DataBlob** struct used to store the random number. The value cannot be null. Before calling this method, initialize **out** to 0. Do not set the **data** field of **out**. |

**Returns**

| Type | Description |
| --- | --- |
| [OH_Crypto_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-crypto-common-h#oh_crypto_errcode) | **CRYPTO_SUCCESS**: The operation is successful. **CRYPTO_PARAMETER_CHECK_FAILED**: **ctx** or **out** is null, or **len** is less than or equal to 0. **CRYPTO_NOT_SUPPORTED**: The operation or algorithm is not supported. **CRYPTO_MEMORY_ERROR**: The memory operation fails. **CRYPTO_OPERTION_ERROR**: The cryptographic operation fails. |

#### OH_CryptoRand_GetAlgoName()

```
const char *OH_CryptoRand_GetAlgoName(OH_CryptoRand *ctx)
```

**Description**

Obtains the algorithm name of the random number generator.

**Since**: 20

**Parameters**

| Name | Description |
| --- | --- |
| [OH_CryptoRand](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-cryptorandapi-oh-cryptorand) *ctx | Input parameter, indicating the random number generator context. The value cannot be null. |

**Returns**

| Type | Description |
| --- | --- |
| const char * | Name of the random number generator algorithm, which does not need to be released by the caller. This value cannot be used after the context is destroyed. |

#### OH_CryptoRand_SetSeed()

```
OH_Crypto_ErrCode OH_CryptoRand_SetSeed(OH_CryptoRand *ctx, Crypto_DataBlob *seed)
```

**Description**

Sets the seed of a random number generator.

**Since**: 20

**Parameters**

| Name | Description |
| --- | --- |
| [OH_CryptoRand](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-cryptorandapi-oh-cryptorand) *ctx | Input parameter, indicating the random number generator context. The value cannot be null. |
| [Crypto_DataBlob](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-cryptocommonapi-crypto-datablob) *seed | Input parameter, indicating the seed data. This API performs deep copy of the data in **seed**. The caller can immediately release **seed** after the API returns a result. The value cannot be null. |

**Returns**

| Type | Description |
| --- | --- |
| [OH_Crypto_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-crypto-common-h#oh_crypto_errcode) | **CRYPTO_SUCCESS**: The operation is successful. **CRYPTO_PARAMETER_CHECK_FAILED**: **ctx** is null, or **seed** is invalid. For example, **seed** is null, **data** in **seed** is null, **len** in **seed** is **0**, or **len** in ***seed** exceeds the value of **INT_MAX**. **CRYPTO_NOT_SUPPORTED**: The operation or algorithm is not supported. **CRYPTO_MEMORY_ERROR**: The memory operation fails. **CRYPTO_OPERTION_ERROR**: The cryptographic operation fails. |

#### OH_CryptoRand_EnableHardwareEntropy()

```
OH_Crypto_ErrCode OH_CryptoRand_EnableHardwareEntropy(OH_CryptoRand *ctx)
```

**Description**

Enables the hardware entropy source.

**Since**: 21

**Parameters**

| Name | Description |
| --- | --- |
| [OH_CryptoRand](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-cryptorandapi-oh-cryptorand) *ctx | Input parameter, indicating the random number generator context. The value cannot be null. |

**Returns**

| Type | Description |
| --- | --- |
| [OH_Crypto_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-crypto-common-h#oh_crypto_errcode) | **CRYPTO_SUCCESS**: The operation is successful. **CRYPTO_PARAMETER_CHECK_FAILED**: **ctx** is null. **CRYPTO_NOT_SUPPORTED**: The operation or algorithm is not supported. **CRYPTO_MEMORY_ERROR**: The memory operation fails. **CRYPTO_OPERTION_ERROR**: The cryptographic operation fails. |

#### OH_CryptoRand_Destroy()

```
void OH_CryptoRand_Destroy(OH_CryptoRand *ctx)
```

**Description**

Destroys the random number generator context.

**Since**: 20

**Parameters**

| Name | Description |
| --- | --- |
| [OH_CryptoRand](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-cryptorandapi-oh-cryptorand) *ctx | Input parameter, indicating the random number generator context. |

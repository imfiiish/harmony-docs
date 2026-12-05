---
title: "crypto_key_agreement.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-crypto-key-agreement-h
fileName: capi-crypto-key-agreement-h
lang: en
section: "Guides and API references > API references > System > Security > Crypto Architecture Kit > C APIs > Header Files"
updated: "2026-12-02 12:02:32"
---
# crypto_key_agreement.h

#### Overview

Defines key agreement APIs.

**Header file**: <CryptoArchitectureKit/crypto_key_agreement.h>

**Library**: libohcrypto.so

**System capability**: SystemCapability.Security.CryptoFramework

**Since**: 20

**Related module**: [CryptoKeyAgreementApi](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-cryptokeyagreementapi)

#### Summary

#### Structs

| Name | typedef Keyword | Description |
| --- | --- | --- |
| [OH_CryptoKeyAgreement](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-cryptokeyagreementapi-oh-cryptokeyagreement) | OH_CryptoKeyAgreement | Defines a struct for key agreement, which indicates the key agreement context. |

#### Functions

| Name | Description |
| --- | --- |
| [OH_Crypto_ErrCode OH_CryptoKeyAgreement_Create(const char *algoName, OH_CryptoKeyAgreement **ctx)](#oh_cryptokeyagreement_create) | Creates a key agreement context based on the given algorithm name. Note: The created resource must be destroyed by calling [OH_CryptoKeyAgreement_Destroy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-crypto-key-agreement-h#oh_cryptokeyagreement_destroy). |
| [OH_Crypto_ErrCode OH_CryptoKeyAgreement_GenerateSecret(OH_CryptoKeyAgreement *ctx, OH_CryptoPrivKey *privkey, OH_CryptoPubKey *pubkey, Crypto_DataBlob *secret)](#oh_cryptokeyagreement_generatesecret) | Generates a shared secret value. Note: After the use is complete, the memory for storing the **secret** parameter must be released by calling [OH_Crypto_FreeDataBlob](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-crypto-common-h#oh_crypto_freedatablob). |
| [void OH_CryptoKeyAgreement_Destroy(OH_CryptoKeyAgreement *ctx)](#oh_cryptokeyagreement_destroy) | Destroys the key agreement context. |

#### Function Description

#### OH_CryptoKeyAgreement_Create()

```
OH_Crypto_ErrCode OH_CryptoKeyAgreement_Create(const char *algoName, OH_CryptoKeyAgreement **ctx)
```

**Description**

Creates a key agreement context based on the given algorithm name.

Note: The created resource must be destroyed by calling [OH_CryptoKeyAgreement_Destroy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-crypto-key-agreement-h#oh_cryptokeyagreement_destroy).

**Since**: 20

**Parameters**

| Name | Description |
| --- | --- |
| const char *algoName | [in] Key agreement algorithm name, which cannot be null. The options are as follows: - ECDH algorithms supported since API version 20: **ECC224**, **ECC256**, **ECC384**, and **ECC521**. - ECDH BrainPool algorithms supported since API version 20: **ECC_BrainPoolP160r1**, **ECC_BrainPoolP160t1**, **ECC_BrainPoolP192r1**, **ECC_BrainPoolP192t1**, **ECC_BrainPoolP224r1**, **ECC_BrainPoolP224t1**, **ECC_BrainPoolP256r1**, **ECC_BrainPoolP256t1**, **ECC_BrainPoolP320r1**, **ECC_BrainPoolP320t1**, **ECC_BrainPoolP384r1**, **ECC_BrainPoolP384t1**, **ECC_BrainPoolP512r1**, and **ECC_BrainPoolP512t1**. - Since API version 20, **ECC_Secp256k1** is supported. - Since API version 20, **X25519** is supported. - DH algorithms supported since API version 20: **DH_modp1536**, **DH_modp2048**, **DH_modp3072**, **DH_modp4096**, **DH_modp6144**, **DH_modp8192**, **DH_ffdhe2048**, **DH_ffdhe3072**, **DH_ffdhe4096**, **DH_ffdhe6144**, and **DH_ffdhe8192**. - Since API version 26.0.0, **ECC192** is supported. |
| [OH_CryptoKeyAgreement](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-cryptokeyagreementapi-oh-cryptokeyagreement) **ctx | [out] Pointer to the key agreement context. The value of **ctx** cannot be null, but the value of ***ctx** must be null. |

**Returns**

| Type | Description |
| --- | --- |
| [OH_Crypto_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-crypto-common-h#oh_crypto_errcode) | **CRYPTO_SUCCESS**: The operation is successful. **CRYPTO_PARAMETER_CHECK_FAILED**: **algoName** or **ctx** is **NULL**. **CRYPTO_NOT_SUPPORTED**: The algorithm is not supported. **CRYPTO_MEMORY_ERROR**: Memory allocation fails. **CRYPTO_OPERTION_ERROR**: Key agreement fails. |

**Reference**

[OH_CryptoKeyAgreement_GenerateSecret](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-crypto-key-agreement-h#oh_cryptokeyagreement_generatesecret) for generating a shared secret value.

#### OH_CryptoKeyAgreement_GenerateSecret()

```
OH_Crypto_ErrCode OH_CryptoKeyAgreement_GenerateSecret(OH_CryptoKeyAgreement *ctx, OH_CryptoPrivKey *privkey, OH_CryptoPubKey *pubkey, Crypto_DataBlob *secret)
```

**Description**

Generates a shared secret value.

Note: After the use is complete, the memory for storing the **secret** parameter must be released by calling [OH_Crypto_FreeDataBlob](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-crypto-common-h#oh_crypto_freedatablob).

**Since**: 20

**Parameters**

| Name | Description |
| --- | --- |
| [OH_CryptoKeyAgreement](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-cryptokeyagreementapi-oh-cryptokeyagreement) *ctx | Input parameter, indicating a pointer to the key agreement context. The value cannot be null. |
| [OH_CryptoPrivKey](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-cryptoasymkeyapi-oh-cryptoprivkey) *privkey | Input parameter, indicating a private key. The value cannot be null. |
| [OH_CryptoPubKey](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-cryptoasymkeyapi-oh-cryptopubkey) *pubkey | Input parameter, indicating a public key. The value cannot be null. |
| [Crypto_DataBlob](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-cryptocommonapi-crypto-datablob) *secret | Output parameter, indicating a pointer to the **Crypto_DataBlob** struct used to store the shared secret value. The value cannot be null. Before calling this method, initialize **secret** to 0. Do not set the **data** field of **secret**. |

**Returns**

| Type | Description |
| --- | --- |
| [OH_Crypto_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-crypto-common-h#oh_crypto_errcode) | **CRYPTO_SUCCESS**: The operation is successful. **CRYPTO_PARAMETER_CHECK_FAILED**: **ctx**, **privkey**, **pubkey**, or **secret** is null. **CRYPTO_NOT_SUPPORTED**: The algorithm is not supported. **CRYPTO_MEMORY_ERROR**: Memory allocation fails. **CRYPTO_OPERTION_ERROR**: Key agreement fails. Possible causes: The public key and private key do not belong to the same curve or algorithm, or the public key data is invalid. |

#### OH_CryptoKeyAgreement_Destroy()

```
void OH_CryptoKeyAgreement_Destroy(OH_CryptoKeyAgreement *ctx)
```

**Description**

Destroys the key agreement context.

**Since**: 20

**Parameters**

| Name | Description |
| --- | --- |
| [OH_CryptoKeyAgreement](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-cryptokeyagreementapi-oh-cryptokeyagreement) *ctx | Input parameter, indicating a pointer to the key agreement context. |

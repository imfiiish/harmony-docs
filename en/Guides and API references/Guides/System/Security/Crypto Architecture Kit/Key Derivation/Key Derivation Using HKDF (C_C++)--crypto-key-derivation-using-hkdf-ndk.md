---
title: "Key Derivation Using HKDF (C/C++)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/crypto-key-derivation-using-hkdf-ndk
fileName: crypto-key-derivation-using-hkdf-ndk
lang: en
section: "Guides and API references > Guides > System > Security > Crypto Architecture Kit > Key Derivation"
updated: "2026-12-02 11:53:15"
---
# Key Derivation Using HKDF (C/C++)

For details about the corresponding algorithm specifications, see [HKDF](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/crypto-key-derivation-overview#hkdf).

#### Adding the Dynamic Library in the CMake Script

```
target_link_libraries(entry PUBLIC libohcrypto.so)
```

#### How to Develop

1. Call [OH_CryptoKdfParams_Create](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-crypto-kdf-h#oh_cryptokdfparams_create) with the string parameter **HKDF** to create a key derivation parameter object.
2. Call [OH_CryptoKdfParams_SetParam](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-crypto-kdf-h#oh_cryptokdfparams_setparam) to set the parameters required by HKDF. Example:
  - CRYPTO_KDF_KEY_DATABLOB: original key material used to generate a derived key.
  - CRYPTO_KDF_SALT_DATABLOB: salt value.
  - CRYPTO_KDF_INFO_DATABLOB: (optional) application-specific information.
3. Call [OH_CryptoKdf_Create](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-crypto-kdf-h#oh_cryptokdf_create) with the string parameter **HKDF|SHA256|EXTRACT_AND_EXPAND** to create a key derivation function object.
4. Call [OH_CryptoKdf_Derive](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-crypto-kdf-h#oh_cryptokdf_derive) and specify the byte length of the target key.

```
#include "CryptoArchitectureKit/crypto_architecture_kit.h"
#include <cstdio>
#include <cstring>
#include "file.h"

static OH_Crypto_ErrCode setParams(OH_CryptoKdfParams **params)
{
    const char *keyData = "012345678901234567890123456789";
    Crypto_DataBlob key = {
        .data = reinterpret_cast<uint8_t *>(const_cast<char *>(keyData)),
        .len = strlen(keyData)
    };
    OH_Crypto_ErrCode ret = OH_CryptoKdfParams_SetParam(*params, CRYPTO_KDF_KEY_DATABLOB, &key);
    if (ret != CRYPTO_SUCCESS) {
        OH_CryptoKdfParams_Destroy(*params);
        *params = nullptr;
        return ret;
    }

    // Set the salt value.
    const char *saltData = "saltstring";
    Crypto_DataBlob salt = {
        .data = reinterpret_cast<uint8_t *>(const_cast<char *>(saltData)),
        .len = strlen(saltData)
    };
    ret = OH_CryptoKdfParams_SetParam(*params, CRYPTO_KDF_SALT_DATABLOB, &salt);
    if (ret != CRYPTO_SUCCESS) {
        OH_CryptoKdfParams_Destroy(*params);
        *params = nullptr;
        return ret;
    }

    // (Optional) Set application-specific information.
    const char *infoData = "infostring";
    Crypto_DataBlob info = {
        .data = reinterpret_cast<uint8_t *>(const_cast<char *>(infoData)),
        .len = strlen(infoData)
    };
    ret = OH_CryptoKdfParams_SetParam(*params, CRYPTO_KDF_INFO_DATABLOB, &info);
    if (ret != CRYPTO_SUCCESS) {
        OH_CryptoKdfParams_Destroy(*params);
        *params = nullptr;
        return ret;
    }
    return CRYPTO_SUCCESS;
}

OH_Crypto_ErrCode doTestHkdf()
{
    // Create an HKDF parameter object.
    OH_CryptoKdfParams *params = nullptr;
    OH_Crypto_ErrCode ret = OH_CryptoKdfParams_Create("HKDF", &params);
    if (ret != CRYPTO_SUCCESS) {
        return ret;
    }

    ret = setParams(&params);
    if (ret != CRYPTO_SUCCESS) {
        return ret;
    }

    // Create a key derivation function object.
    OH_CryptoKdf *kdfCtx = nullptr;
    ret = OH_CryptoKdf_Create("HKDF|SHA256|EXTRACT_AND_EXPAND", &kdfCtx);
    if (ret != CRYPTO_SUCCESS) {
        OH_CryptoKdfParams_Destroy(params);
        return ret;
    }

    // Derive a key.
    Crypto_DataBlob out = {0};
    uint32_t keyLength = 32; // Generate a 32-byte key.
    ret = OH_CryptoKdf_Derive(kdfCtx, params, keyLength, &out);
    if (ret != CRYPTO_SUCCESS) {
        OH_CryptoKdf_Destroy(kdfCtx);
        OH_CryptoKdfParams_Destroy(params);
        return ret;
    }

    printf("Derived key length: %u\n", out.len);

    // Free resources.
    OH_Crypto_FreeDataBlob(&out);
    OH_CryptoKdf_Destroy(kdfCtx);
    OH_CryptoKdfParams_Destroy(params);
    return CRYPTO_SUCCESS;
}
```

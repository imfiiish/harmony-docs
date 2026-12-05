---
title: "Key Derivation Using PBKDF2 (C/C++)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/crypto-key-derivation-using-pbkdf2-ndk
fileName: crypto-key-derivation-using-pbkdf2-ndk
lang: en
section: "Guides and API references > Guides > System > Security > Crypto Architecture Kit > Key Derivation"
updated: "2026-12-02 11:53:04"
---
# Key Derivation Using PBKDF2 (C/C++)

For details about the corresponding algorithm specifications, see [PBKDF2](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/crypto-key-derivation-overview#pbkdf2).

#### Adding the Dynamic Library in the CMake Script

```
target_link_libraries(entry PUBLIC libohcrypto.so)
```

#### How to Develop

1. Call [OH_CryptoKdfParams_Create](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-crypto-kdf-h#oh_cryptokdfparams_create) with the string parameter **PBKDF2** to create a key derivation parameter object.
2. Call [OH_CryptoKdfParams_SetParam](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-crypto-kdf-h#oh_cryptokdfparams_setparam) to set the parameters required by PBKDF2. Example:
  - CRYPTO_KDF_KEY_DATABLOB: original password used to generate the derived key.
  - CRYPTO_KDF_SALT_DATABLOB: salt value.
  - CRYPTO_KDF_ITER_COUNT_INT: number of iterations. The value must be a positive integer.
3. Call [OH_CryptoKdf_Create](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-crypto-kdf-h#oh_cryptokdf_create) with the string parameter **PBKDF2|SHA256** to create a key derivation function object.
4. Call [OH_CryptoKdf_Derive](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-crypto-kdf-h#oh_cryptokdf_derive) and specify the byte length of the target key.

```
#include "CryptoArchitectureKit/crypto_architecture_kit.h"
#include <cstdio>
#include <cstring>
#include "file.h"

static OH_Crypto_ErrCode setParams(OH_CryptoKdfParams **params)
{
    char password[] = "123456";
    const char *salt = "saltstring";
    int iterations = 10000;
    // Set the password.
    Crypto_DataBlob passwordBlob = {
        .data = reinterpret_cast<uint8_t *>(const_cast<char *>(password)),
        .len = strlen(password)
    };
    OH_Crypto_ErrCode ret = OH_CryptoKdfParams_SetParam(*params, CRYPTO_KDF_KEY_DATABLOB, &passwordBlob);
    if (ret != CRYPTO_SUCCESS) {
        (void)memset(password, 0, sizeof(password));
        OH_CryptoKdfParams_Destroy(*params);
        *params = nullptr;
        return ret;
    }

    // Set the salt value.
    Crypto_DataBlob saltBlob = {
        .data = reinterpret_cast<uint8_t *>(const_cast<char *>(salt)),
        .len = strlen(salt)
    };
    ret = OH_CryptoKdfParams_SetParam(*params, CRYPTO_KDF_SALT_DATABLOB, &saltBlob);
    if (ret != CRYPTO_SUCCESS) {
        (void)memset(password, 0, sizeof(password));
        OH_CryptoKdfParams_Destroy(*params);
        *params = nullptr;
        return ret;
    }

    // Set the number of iterations.
    Crypto_DataBlob iterationsBlob = {
        .data = reinterpret_cast<uint8_t *>(&iterations),
        .len = sizeof(int)
    };
    ret = OH_CryptoKdfParams_SetParam(*params, CRYPTO_KDF_ITER_COUNT_INT, &iterationsBlob);
    if (ret != CRYPTO_SUCCESS) {
        (void)memset(password, 0, sizeof(password));
        OH_CryptoKdfParams_Destroy(*params);
        *params = nullptr;
        return ret;
    }
    return CRYPTO_SUCCESS;
}

OH_Crypto_ErrCode doTestPbkdf2()
{
    // Create a PBKDF2 parameter object.
    OH_CryptoKdfParams *params = nullptr;
    OH_Crypto_ErrCode ret = OH_CryptoKdfParams_Create("PBKDF2", &params);
    if (ret != CRYPTO_SUCCESS) {
        return ret;
    }

    ret = setParams(&params);
    if (ret != CRYPTO_SUCCESS) {
        return ret;
    }

    // Create a key derivation function object.
    OH_CryptoKdf *kdfCtx = nullptr;
    ret = OH_CryptoKdf_Create("PBKDF2|SHA256", &kdfCtx);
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

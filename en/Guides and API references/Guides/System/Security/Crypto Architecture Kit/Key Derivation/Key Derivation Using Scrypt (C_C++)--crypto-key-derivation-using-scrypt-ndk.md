---
title: "Key Derivation Using Scrypt (C/C++)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/crypto-key-derivation-using-scrypt-ndk
fileName: crypto-key-derivation-using-scrypt-ndk
lang: en
section: "Guides and API references > Guides > System > Security > Crypto Architecture Kit > Key Derivation"
updated: "2026-12-02 11:53:18"
---
# Key Derivation Using Scrypt (C/C++)

For details about the corresponding algorithm specifications, see [Scrypt](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/crypto-key-derivation-overview#scrypt).

#### Adding the Dynamic Library in the CMake Script

```
target_link_libraries(entry PUBLIC libohcrypto.so)
```

#### How to Develop

1. Call [OH_CryptoKdfParams_Create](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-crypto-kdf-h#oh_cryptokdfparams_create) and specify the string parameter **SCRYPT** to create a key derivation parameter object.
2. Call [OH_CryptoKdfParams_SetParam](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-crypto-kdf-h#oh_cryptokdfparams_setparam) to set the parameters required by SCRYPT.
  When a key derivation failure occurs, check whether the following parameters are set:
  - CRYPTO_KDF_KEY_DATABLOB: original password used to generate the derived key.
  - CRYPTO_KDF_SALT_DATABLOB: salt value.
  - CRYPTO_KDF_SCRYPT_N_UINT64: CPU/memory overhead, which must be a power of 2.
  - CRYPTO_KDF_SCRYPT_R_UINT64: block size, which affects the degree of parallelism.
  - CRYPTO_KDF_SCRYPT_P_UINT64: parallelization.
  - CRYPTO_KDF_SCRYPT_MAX_MEM_UINT64: maximum memory limit (bytes).
3. Call [OH_CryptoKdf_Create](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-crypto-kdf-h#oh_cryptokdf_create) and specify the string parameter **SCRYPT** to create a key derivation function object.
4. Call [OH_CryptoKdf_Derive](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-crypto-kdf-h#oh_cryptokdf_derive) and specify the byte length of the target key.

```
#include "CryptoArchitectureKit/crypto_architecture_kit.h"
#include "CryptoArchitectureKit/crypto_kdf.h"
#include <cstdio>
#include <cstring>
#include "file.h"

static OH_Crypto_ErrCode doSetSaltAndPassword(OH_CryptoKdfParams **params)
{
    const char *password = "123456";
    const char *salt = "saltstring";
    Crypto_DataBlob saltBlob = {
        .data = reinterpret_cast<uint8_t *>(const_cast<char *>(salt)),
        .len = strlen(salt)
    };
    Crypto_DataBlob passwordBlob = {
        .data = reinterpret_cast<uint8_t *>(const_cast<char *>(password)),
        .len = strlen(password)
    };
    OH_Crypto_ErrCode ret = OH_CryptoKdfParams_SetParam(*params, CRYPTO_KDF_KEY_DATABLOB, &passwordBlob);
    if (ret != CRYPTO_SUCCESS) {
        return ret;
    }

    ret = OH_CryptoKdfParams_SetParam(*params, CRYPTO_KDF_SALT_DATABLOB, &saltBlob);
    if (ret != CRYPTO_SUCCESS) {
        return ret;
    }
    return CRYPTO_SUCCESS;
}

// Function for setting parameters.
static OH_Crypto_ErrCode doScryptSetParams(OH_CryptoKdfParams **params)
{
    OH_Crypto_ErrCode ret = OH_CryptoKdfParams_Create("SCRYPT", params);
    if (ret != CRYPTO_SUCCESS) {
        return ret;
    }

    uint64_t n = 1024; // CPU/memory overhead.
    uint64_t r = 8; // Block size.
    uint64_t p = 16; // Parallelization.
    uint64_t maxMem = 1067008; // Maximum memory limit (bytes).

    Crypto_DataBlob nData = { .data = reinterpret_cast<uint8_t *>(&n), .len = sizeof(uint64_t) };
    Crypto_DataBlob rData = { .data = reinterpret_cast<uint8_t *>(&r), .len = sizeof(uint64_t) };
    Crypto_DataBlob pData = { .data = reinterpret_cast<uint8_t *>(&p), .len = sizeof(uint64_t) };
    Crypto_DataBlob maxMemData = { .data = reinterpret_cast<uint8_t *>(&maxMem), .len = sizeof(uint64_t) };

    ret = doSetSaltAndPassword(params);
    if (ret != CRYPTO_SUCCESS) {
        goto end;
    }

    ret = OH_CryptoKdfParams_SetParam(*params, CRYPTO_KDF_SCRYPT_N_UINT64, &nData);
    if (ret != CRYPTO_SUCCESS) {
        goto end;
    }
    ret = OH_CryptoKdfParams_SetParam(*params, CRYPTO_KDF_SCRYPT_R_UINT64, &rData);
    if (ret != CRYPTO_SUCCESS) {
        goto end;
    }
    ret = OH_CryptoKdfParams_SetParam(*params, CRYPTO_KDF_SCRYPT_P_UINT64, &pData);
    if (ret != CRYPTO_SUCCESS) {
        goto end;
    }
    ret = OH_CryptoKdfParams_SetParam(*params, CRYPTO_KDF_SCRYPT_MAX_MEM_UINT64, &maxMemData);
    if (ret != CRYPTO_SUCCESS) {
        goto end;
    }
    return ret;

end:
    OH_CryptoKdfParams_Destroy(*params);
    *params = nullptr;
    return ret;
}

static OH_Crypto_ErrCode doScryptDerive(OH_CryptoKdfParams *params, uint32_t keyLength, Crypto_DataBlob *out)
{
    // Create a key derivation function object.
    OH_CryptoKdf *kdfCtx = nullptr;
    OH_Crypto_ErrCode ret = OH_CryptoKdf_Create("SCRYPT", &kdfCtx);
    if (ret != CRYPTO_SUCCESS) {
        return ret;
    }

    // Derive a key.
    ret = OH_CryptoKdf_Derive(kdfCtx, params, keyLength, out);
    if (ret != CRYPTO_SUCCESS) {
        OH_CryptoKdf_Destroy(kdfCtx);
        return ret;
    }

    printf("Derived key length: %u\n", out->len);

    OH_CryptoKdf_Destroy(kdfCtx);
    return ret;
}

OH_Crypto_ErrCode doTestScrypt()
{
    OH_CryptoKdfParams *params = nullptr;
    Crypto_DataBlob out = {0};
    uint32_t keyLength = 32; // Generate a 32-byte key.

    // Set parameters.
    OH_Crypto_ErrCode ret = doScryptSetParams(&params);
    if (ret != CRYPTO_SUCCESS) {
        return ret;
    }

    // Derive a key.
    ret = doScryptDerive(params, keyLength, &out);
    if (ret != CRYPTO_SUCCESS) {
        OH_CryptoKdfParams_Destroy(params);
        return ret;
    }

    // Free resources.
    OH_Crypto_FreeDataBlob(&out);
    OH_CryptoKdfParams_Destroy(params);
    return CRYPTO_SUCCESS;
}
```

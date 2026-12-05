---
title: "Randomly Generating a Symmetric Key (C/C++)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/crypto-generate-sym-key-randomly-ndk
fileName: crypto-generate-sym-key-randomly-ndk
lang: en
section: "Guides and API references > Guides > System > Security > Crypto Architecture Kit > Key Generation and Conversion"
updated: "2026-12-02 11:53:03"
---
# Randomly Generating a Symmetric Key (C/C++)

The following uses AES and SM4 as an example to describe how to randomly generate a symmetric key (**OH_CryptoSymKey**).

The symmetric key object may be used for subsequent encryption and decryption operations, and binary data may be used for storage or transmission.

#### Adding the Dynamic Library in the CMake Script

```
target_link_libraries(entry PUBLIC libohcrypto.so)
```

#### Randomly Generating an AES Key

For the corresponding algorithm specifications, see [Symmetric Key Generation and Conversion Specifications: AES](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/crypto-key-generation-conversion#aes).

1. Call [OH_CryptoSymKeyGenerator_Create](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-crypto-sym-key-h#oh_cryptosymkeygenerator_create) with the string parameter **'AES256'** to create a symmetric key generator (**OH_CryptoSymKeyGenerator**) object for a 256-bit AES key.
2. Call [OH_CryptoSymKeyGenerator_Generate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-crypto-sym-key-h#oh_cryptosymkeygenerator_generate) to randomly generate a symmetric key object (**OH_CryptoSymKey**).
3. Call [OH_CryptoSymKey_GetKeyData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-crypto-sym-key-h#oh_cryptosymkey_getkeydata) to obtain the binary data of the key object.

```
#include "CryptoArchitectureKit/crypto_common.h"
#include "CryptoArchitectureKit/crypto_sym_key.h"
#include "file.h"

OH_Crypto_ErrCode testGenerateSymKey()
{
    OH_CryptoSymKeyGenerator *ctx = nullptr;
    OH_CryptoSymKey *keyCtx = nullptr;
    Crypto_DataBlob out = {.data = nullptr, .len = 0};
    OH_Crypto_ErrCode ret = OH_CryptoSymKeyGenerator_Create("AES256", &ctx);
    if (ret != CRYPTO_SUCCESS) {
        return ret;
    }
    ret = OH_CryptoSymKeyGenerator_Generate(ctx, &keyCtx);
    if (ret != CRYPTO_SUCCESS) {
        OH_CryptoSymKeyGenerator_Destroy(ctx);
        return ret;
    }
    ret = OH_CryptoSymKey_GetKeyData(keyCtx, &out);
    OH_CryptoSymKeyGenerator_Destroy(ctx);
    OH_CryptoSymKey_Destroy(keyCtx);
    if (ret != CRYPTO_SUCCESS) {
        return ret;
    }
    OH_Crypto_FreeDataBlob(&out);
    return ret;
}
```

#### Randomly Generating an SM4 Key

For the corresponding algorithm specifications, see [Symmetric Key Generation and Conversion Specifications: SM4](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/crypto-key-generation-conversion#sm4).

1. Call [OH_CryptoSymKeyGenerator_Create](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-crypto-sym-key-h#oh_cryptosymkeygenerator_create) with the string parameter **'SM4_128'** to create a symmetric key generator (**OH_CryptoSymKeyGenerator**) object for a 128-bit SM4 key.
2. Call [OH_CryptoSymKeyGenerator_Generate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-crypto-sym-key-h#oh_cryptosymkeygenerator_generate) to randomly generate a symmetric key object (**OH_CryptoSymKey**).
3. Call [OH_CryptoSymKey_GetKeyData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-crypto-sym-key-h#oh_cryptosymkey_getkeydata) to obtain the binary data of the key object.

```
#include "CryptoArchitectureKit/crypto_common.h"
#include "CryptoArchitectureKit/crypto_sym_key.h"
#include "file.h"

OH_Crypto_ErrCode testGenerateSM4Key()
{
    OH_CryptoSymKeyGenerator *ctx = nullptr;
    OH_CryptoSymKey *keyCtx = nullptr;
    Crypto_DataBlob out = {.data = nullptr, .len = 0};
    OH_Crypto_ErrCode ret = OH_CryptoSymKeyGenerator_Create("SM4_128", &ctx);
    if (ret != CRYPTO_SUCCESS) {
        return ret;
    }
    ret = OH_CryptoSymKeyGenerator_Generate(ctx, &keyCtx);
    if (ret != CRYPTO_SUCCESS) {
        OH_CryptoSymKeyGenerator_Destroy(ctx);
        return ret;
    }
    ret = OH_CryptoSymKey_GetKeyData(keyCtx, &out);
    OH_CryptoSymKeyGenerator_Destroy(ctx);
    OH_CryptoSymKey_Destroy(keyCtx);
    if (ret != CRYPTO_SUCCESS) {
        return ret;
    }
    OH_Crypto_FreeDataBlob(&out);
    return ret;
}
```

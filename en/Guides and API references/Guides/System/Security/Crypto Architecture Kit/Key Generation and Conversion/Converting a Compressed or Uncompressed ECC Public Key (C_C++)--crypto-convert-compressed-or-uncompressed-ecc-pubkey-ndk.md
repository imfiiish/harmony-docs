---
title: "Converting a Compressed or Uncompressed ECC Public Key (C/C++)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/crypto-convert-compressed-or-uncompressed-ecc-pubkey-ndk
fileName: crypto-convert-compressed-or-uncompressed-ecc-pubkey-ndk
lang: en
section: "Guides and API references > Guides > System > Security > Crypto Architecture Kit > Key Generation and Conversion"
updated: "2026-12-02 11:53:21"
---
# Converting a Compressed or Uncompressed ECC Public Key (C/C++)

You can generate a public key object [PubKey](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-cryptoasymkeyapi-oh-cryptopubkey) from ECC public key data or obtain the ECC public key data from a public key (**PubKey**) object.

Currently, only complete public key data in compressed or uncompressed format that complies with the X.509 standard is supported for the ECC algorithm. The public key data here must be a complete X.509 public key. For scenarios where only point data is used, see [ECC Compressed/Uncompressed Point Format Conversion](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/crypto-convert-compressed-or-uncompressed-ecc-point).

See [Asymmetric Key Generation and Conversion Specifications: ECC](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/crypto-key-generation-conversion#ecc).

You can pass in a string parameter to specify the format of the ECC public key data to obtain. To obtain compressed data that complies with the X.509 standard, pass in **"X509|COMPRESSED"**. To obtain uncompressed data, pass in **"X509|UNCOMPRESSED"**.

#### Adding the Dynamic Library in the CMake Script

```
target_link_libraries(entry PUBLIC libohcrypto.so)
```

#### Converting Uncompressed Public Key Data to Compressed Public Key Data

1. Specify uncompressed ECC public key data of the uint8_t type and encapsulate the data into a [Crypto_DataBlob](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-cryptocommonapi-crypto-datablob) object.
  The public key and private key can be passed separately. In this example, the non-compressed public key is passed.
2. Call [OH_CryptoAsymKeyGenerator_Create](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-crypto-asym-key-h#oh_cryptoasymkeygenerator_create) with the string parameter 'ECC_BrainPoolP256r1' to create an asymmetric key generator (**OH_CryptoAsymKeyGenerator**) with the ECC algorithm and a key length of 256 bits.
3. Call [OH_CryptoAsymKeyGenerator_Convert](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-crypto-asym-key-h#oh_cryptoasymkeygenerator_convert) and pass the encapsulated [Crypto_DataBlob](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-cryptocommonapi-crypto-datablob) to generate an asymmetric key object (**OH_CryptoKeyPair**).
4. Call [OH_CryptoPubKey_Encode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-crypto-asym-key-h#oh_cryptopubkey_encode) with the parameter set to **'X509|COMPRESSED'** to obtain the byte stream of the compressed public key data.

```
#include "CryptoArchitectureKit/crypto_common.h"
#include "CryptoArchitectureKit/crypto_asym_key.h"

OH_Crypto_ErrCode doTestEccDataConvert()
{
    OH_CryptoAsymKeyGenerator *generator = nullptr;
    OH_CryptoKeyPair *keyPair = nullptr;
    Crypto_DataBlob returnBlob = { .data = nullptr, .len = 0 };
    OH_Crypto_ErrCode ret = CRYPTO_INVALID_PARAMS;

    ret = OH_CryptoAsymKeyGenerator_Create("ECC_BrainPoolP256r1", &generator);
    if (ret != CRYPTO_SUCCESS) {
        return ret;
    }
    uint8_t pubKeyBlobData[] = {
        48, 90, 48, 20, 6, 7, 42, 134, 72, 206, 61, 2, 1, 6, 9, 43, 36, 3, 3, 2,
        8, 1, 1, 7, 3, 66, 0, 4, 143, 39, 57, 249, 145, 50, 63, 222, 35, 70, 178,
        121, 202, 154, 21, 146, 129, 75, 76, 63, 8, 195, 157, 111, 40, 217, 215,
        148, 120, 224, 205, 82, 83, 92, 185, 21, 211, 184, 5, 19, 114, 33, 86, 85,
        228, 123, 242, 206, 200, 98, 178, 184, 130, 35, 232, 45, 5, 202, 189, 11,
        46, 163, 156, 152
    };
    Crypto_DataBlob pubKeyUncompressedBlob = {
        .data = pubKeyBlobData,
        .len = sizeof(pubKeyBlobData),
    };
    ret = OH_CryptoAsymKeyGenerator_Convert(generator, CRYPTO_DER, &pubKeyUncompressedBlob, nullptr, &keyPair);
    if (ret != CRYPTO_SUCCESS) {
        OH_CryptoAsymKeyGenerator_Destroy(generator);
        return ret;
    }

    OH_CryptoPubKey *pubKey = OH_CryptoKeyPair_GetPubKey(keyPair);
    ret = OH_CryptoPubKey_Encode(pubKey, CRYPTO_DER, "X509|COMPRESSED", &returnBlob);
    if (ret != CRYPTO_SUCCESS) {
        OH_CryptoAsymKeyGenerator_Destroy(generator);
        OH_CryptoKeyPair_Destroy(keyPair);
        return ret;
    }
    OH_Crypto_FreeDataBlob(&returnBlob);
    OH_CryptoAsymKeyGenerator_Destroy(generator);
    OH_CryptoKeyPair_Destroy(keyPair);
    return ret;
}
```

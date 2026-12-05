---
title: "Key Agreement Using DH (C/C++)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/crypto-key-agreement-using-dh-ndk
fileName: crypto-key-agreement-using-dh-ndk
lang: en
section: "Guides and API references > Guides > System > Security > Crypto Architecture Kit > Key Agreement"
updated: "2026-12-02 11:53:18"
---
# Key Agreement Using DH (C/C++)

For details about the algorithm specifications, see [DH](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/crypto-key-agreement-overview#dh).

#### Adding the Dynamic Library in the CMake Script

```
target_link_libraries(entry PUBLIC libohcrypto.so)
```

#### How to Develop

1. Call [OH_CryptoAsymKeyGenerator_Create](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-crypto-asym-key-h#oh_cryptoasymkeygenerator_create) and [OH_CryptoAsymKeyGenerator_Generate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-crypto-asym-key-h#oh_cryptoasymkeygenerator_generate) to generate an asymmetric key (**keyPair**) of the DH_modp1536 type.
  To learn how to generate a DH asymmetric key, refer to the following example, along with [DH Asymmetric Key Generation and Conversion Specifications](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/crypto-key-generation-conversion#dh) and [Randomly Generating an Asymmetric Key Pair](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/crypto-generate-asym-key-pair-randomly-ndk). Note that the reference documents may differ from the current example in input parameters. Pay attention to these differences when reading.
2. Call [OH_CryptoKeyAgreement_Create](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-crypto-key-agreement-h#oh_cryptokeyagreement_create) and specify the string parameter **DH_modp1536** to create a key agreement generator of the DH_modp1536 type.
3. Call [OH_CryptoKeyAgreement_GenerateSecret](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-crypto-key-agreement-h#oh_cryptokeyagreement_generatesecret) to perform key agreement based on the passed private key (**keyPair.priKey**) and public key (**keyPair.pubKey**) and return the shared key.

```
#include "CryptoArchitectureKit/crypto_architecture_kit.h"
#include "CryptoArchitectureKit/crypto_key_agreement.h"
#include "file.h"
#include <cstdio>
#include <cstring>

static OH_Crypto_ErrCode GenerateSecret(OH_CryptoKeyAgreement *dhKeyAgreement, OH_CryptoKeyPair *keyPairA,
    OH_CryptoKeyPair *keyPairB, Crypto_DataBlob *secret)
{
    OH_CryptoPrivKey *privKey = OH_CryptoKeyPair_GetPrivKey(keyPairA);
    OH_CryptoPubKey *pubKey = OH_CryptoKeyPair_GetPubKey(keyPairB);
    return OH_CryptoKeyAgreement_GenerateSecret(dhKeyAgreement, privKey, pubKey, secret);
}

static OH_Crypto_ErrCode compareSecrets(const Crypto_DataBlob *secret1, const Crypto_DataBlob *secret2)
{
    if ((secret1->len == secret2->len) &&
        (memcmp(secret1->data, secret2->data, secret1->len) == 0)) {
        return CRYPTO_SUCCESS;
    }
    return CRYPTO_OPERTION_ERROR;
}

OH_Crypto_ErrCode doTestDHKeyAgreement()
{
    OH_CryptoAsymKeyGenerator *dhGen = nullptr;
    OH_CryptoKeyPair *keyPairA = nullptr;
    OH_CryptoKeyPair *keyPairB = nullptr;
    OH_CryptoKeyAgreement *dhKeyAgreement = nullptr;
    Crypto_DataBlob secret1 = { 0 };
    Crypto_DataBlob secret2 = { 0 };
    OH_Crypto_ErrCode ret = OH_CryptoAsymKeyGenerator_Create("DH_modp1536", &dhGen);
    if (ret != CRYPTO_SUCCESS) {
        return ret;
    }

    // Generate public-private key pairs A and B.
    ret = OH_CryptoAsymKeyGenerator_Generate(dhGen, &keyPairA);
    if (ret != CRYPTO_SUCCESS) {
        goto goto_cleanup;
    }

    ret = OH_CryptoAsymKeyGenerator_Generate(dhGen, &keyPairB);
    if (ret != CRYPTO_SUCCESS) {
        goto goto_cleanup;
    }

    ret = OH_CryptoKeyAgreement_Create("DH_modp1536", &dhKeyAgreement);
    if (ret != CRYPTO_SUCCESS) {
        goto goto_cleanup;
    }

    // Use the public key of A and the private key of B to perform key agreement.
    ret = GenerateSecret(dhKeyAgreement, keyPairB, keyPairA, &secret1);
    if (ret != CRYPTO_SUCCESS) {
        goto goto_cleanup;
    }

    // Use the public key of B and the private key of A to perform key agreement.
    ret = GenerateSecret(dhKeyAgreement, keyPairA, keyPairB, &secret2);
    if (ret != CRYPTO_SUCCESS) {
        goto goto_cleanup;
    }

    // Compare the secrets.
    ret = compareSecrets(&secret1, &secret2);
    if (ret != CRYPTO_SUCCESS) {
        printf("dh result is not equal\n");
        goto goto_cleanup;
    }

goto_cleanup:
    OH_Crypto_FreeDataBlob(&secret1);
    OH_Crypto_FreeDataBlob(&secret2);
    OH_CryptoKeyAgreement_Destroy(dhKeyAgreement);
    OH_CryptoKeyPair_Destroy(keyPairA);
    OH_CryptoKeyPair_Destroy(keyPairB);
    OH_CryptoAsymKeyGenerator_Destroy(dhGen);
    return ret;
}
```

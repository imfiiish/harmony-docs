---
title: "Key Agreement Using ECDH (ArkTS)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/crypto-key-agreement-using-ecdh
fileName: crypto-key-agreement-using-ecdh
lang: en
section: "Guides and API references > Guides > System > Security > Crypto Architecture Kit > Key Agreement"
updated: "2026-12-02 11:52:54"
---
# Key Agreement Using ECDH (ArkTS)

For details about the algorithm specifications, see [ECDH](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/crypto-key-agreement-overview#ecdh).

#### How to Develop

1. Call [cryptoFramework.createAsyKeyGenerator](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-cryptoframework#cryptoframeworkcreateasykeygenerator), [AsyKeyGenerator.generateKeyPair](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-cryptoframework#generatekeypair-1), and [AsyKeyGenerator.convertKey](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-cryptoframework#convertkey-3) to generate a 256-bit ECC key pair (**KeyPair**).
  For guidance on generating an ECC asymmetric key, refer to the following example, together with [Asymmetric Key Generation and Conversion Specifications: ECC](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/crypto-key-generation-conversion#ecc) and [Randomly Generating an Asymmetric Key Pair](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/crypto-generate-asym-key-pair-randomly). The referenced documents may differ from the current example in input parameters. Pay attention to these differences when reading.
2. Call [cryptoFramework.createKeyAgreement](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-cryptoframework#cryptoframeworkcreatekeyagreement) with the string parameter **'ECC256'** to create a 256-bit ECC key agreement (**KeyAgreement**) instance.
3. Call [KeyAgreement.generateSecret](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-cryptoframework#generatesecret-1) to perform key agreement with the specified private key (**KeyPair.priKey**) and public key (**KeyPair.pubKey**), and return the shared secret.

- Example: Perform key agreement using **await**.
  ```
  import { cryptoFramework } from '@kit.CryptoArchitectureKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  
  async function ecdhAwait() {
    try {
      // Assume this public-private key pair data is passed in externally.
      let pubKeyArray =
        new Uint8Array([48, 89, 48, 19, 6, 7, 42, 134, 72, 206, 61, 2, 1, 6, 8, 42, 134, 72, 206, 61, 3, 1, 7, 3, 66, 0,
          4, 83, 96, 142, 9, 86, 214, 126, 106, 247, 233, 92, 125, 4, 128, 138, 105, 246, 162, 215, 71, 81, 58, 202, 121,
          26, 105, 211, 55, 130, 45, 236, 143, 55, 16, 248, 75, 167, 160, 167, 106, 2, 152, 243, 44, 68, 66, 0, 167, 99,
          92, 235, 215, 159, 239, 28, 106, 124, 171, 34, 145, 124, 174, 57, 92]);
      let priKeyArray =
        new Uint8Array([48, 49, 2, 1, 1, 4, 32, 115, 56, 137, 35, 207, 0, 60, 191, 90, 61, 136, 105, 210, 16, 27, 4, 171,
          57, 10, 61, 123, 40, 189, 28, 34, 207, 236, 22, 45, 223, 10, 189, 160, 10, 6, 8, 42, 134, 72, 206, 61, 3, 1,
          7]);
      let eccGen = cryptoFramework.createAsyKeyGenerator('ECC256');
      // Externally passed-in public-private key pair A.
      let keyPairA = await eccGen.convertKey({ data: pubKeyArray }, { data: priKeyArray });
      // Internally generated public-private key pair B.
      let keyPairB = await eccGen.generateKeyPair();
      let eccKeyAgreement = cryptoFramework.createKeyAgreement('ECC256');
      // Use A's public key and B's private key for key agreement.
      let secret1 = await eccKeyAgreement.generateSecret(keyPairB.priKey, keyPairA.pubKey);
      // Use A's private key and B's public key for key agreement.
      let secret2 = await eccKeyAgreement.generateSecret(keyPairA.priKey, keyPairB.pubKey);
      // The results of the two agreements should be consistent.
      if (secret1.data.toString() === secret2.data.toString()) {
        console.info('ecdh result: success.');
        console.info('ecdh output: ' + secret1.data);
      } else {
        console.error('ecdh result is not equal.');
      }
    } catch (err) {
      let e: BusinessError = err as BusinessError;
      console.error(`call failed: errCode: ${e.code}, errMsg: ${e.message}`);
    }
  }
  ```
- Example (using synchronous APIs):
  ```
  import { cryptoFramework } from '@kit.CryptoArchitectureKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  
  function ecdhSync() {
    // The public-private key pair data is passed from an external system.
    let pubKeyArray =
      new Uint8Array([48, 89, 48, 19, 6, 7, 42, 134, 72, 206, 61, 2, 1, 6, 8, 42, 134, 72, 206, 61, 3, 1, 7, 3, 66, 0, 4,
        83, 96, 142, 9, 86, 214, 126, 106, 247, 233, 92, 125, 4, 128, 138, 105, 246, 162, 215, 71, 81, 58, 202, 121, 26,
        105, 211, 55, 130, 45, 236, 143, 55, 16, 248, 75, 167, 160, 167, 106, 2, 152, 243, 44, 68, 66, 0, 167, 99, 92,
        235, 215, 159, 239, 28, 106, 124, 171, 34, 145, 124, 174, 57, 92]);
    let priKeyArray =
      new Uint8Array([48, 49, 2, 1, 1, 4, 32, 115, 56, 137, 35, 207, 0, 60, 191, 90, 61, 136, 105, 210, 16, 27, 4, 171,
        57, 10, 61, 123, 40, 189, 28, 34, 207, 236, 22, 45, 223, 10, 189, 160, 10, 6, 8, 42, 134, 72, 206, 61, 3, 1, 7]);
    try {
      let eccGen = cryptoFramework.createAsyKeyGenerator('ECC256');
      // Public/private key pair A passed in from outside.
      let keyPairA = eccGen.convertKeySync({ data: pubKeyArray }, { data: priKeyArray });
      // Public/private key pair B generated internally.
      let keyPairB = eccGen.generateKeyPairSync();
      let eccKeyAgreement = cryptoFramework.createKeyAgreement('ECC256');
      // Perform key agreement using A's public key and B's private key.
      let secret1 = eccKeyAgreement.generateSecretSync(keyPairB.priKey, keyPairA.pubKey);
      // Perform key agreement using A's private key and B's public key.
      let secret2 = eccKeyAgreement.generateSecretSync(keyPairA.priKey, keyPairB.pubKey);
      // The results of the two agreements should be the same.
      if (secret1.data.toString() === secret2.data.toString()) {
        console.info('ecdh result: success.');
        console.info('ecdh output: ' + secret1.data);
      } else {
        console.error('ecdh result is not equal.');
      }
    } catch (err) {
      let e: BusinessError = err as BusinessError;
      console.error(`call failed: errCode: ${e.code}, errMsg: ${e.message}`);
    }
  }
  ```

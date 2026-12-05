---
title: "Key Agreement Using X25519 (ArkTS)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/crypto-key-agreement-using-x25519
fileName: crypto-key-agreement-using-x25519
lang: en
section: "Guides and API references > Guides > System > Security > Crypto Architecture Kit > Key Agreement"
updated: "2026-12-02 11:53:11"
---
# Key Agreement Using X25519 (ArkTS)

For details about the algorithm specifications, see [X25519](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/crypto-key-agreement-overview#x25519).

#### How to Develop

1. Call [cryptoFramework.createAsyKeyGenerator](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-cryptoframework#cryptoframeworkcreateasykeygenerator), [AsyKeyGenerator.generateKeyPair](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-cryptoframework#generatekeypair-1), and [AsyKeyGenerator.convertKey](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-cryptoframework#convertkey-3) to generate an X25519 asymmetric key pair (**KeyPair**).
  For guidance on generating an X25519 asymmetric key pair, refer to the following example, in conjunction with [Asymmetric Key Generation and Conversion Specifications: X25519](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/crypto-key-generation-conversion#x25519) and [Randomly Generating an Asymmetric Key Pair](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/crypto-generate-asym-key-pair-randomly). Note that the referenced documents may differ from the current example in input parameters. Pay attention to these differences when reading.
2. Call [cryptoFramework.createKeyAgreement](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-cryptoframework#cryptoframeworkcreatekeyagreement) with the string parameter **'X25519'** to create a key agreement (**KeyAgreement**) that uses the X25519 key algorithm.
3. Call [KeyAgreement.generateSecret](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-cryptoframework#generatesecret-1) to perform key agreement with the specified private key (**KeyPair.priKey**) and public key (**KeyPair.pubKey**), and return the shared secret.

- Example (using asynchronous APIs):
  ```
  import { cryptoFramework } from '@kit.CryptoArchitectureKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  
  async function x25519Await() {
    try {
      // Assume that this public-private key pair data is passed in externally.
      let pubKeyArray =
        new Uint8Array([48, 42, 48, 5, 6, 3, 43, 101, 110, 3, 33, 0, 36, 98, 216, 106, 74, 99, 179, 203, 81, 145, 147,
          101, 139, 57, 74, 225, 119, 196, 207, 0, 50, 232, 93, 147, 188, 21, 225, 228, 54, 251, 230, 52]);
      let priKeyArray =
        new Uint8Array([48, 46, 2, 1, 0, 48, 5, 6, 3, 43, 101, 110, 4, 34, 4, 32, 112, 65, 156, 73, 65, 89, 183, 39, 119,
          229, 110, 12, 192, 237, 186, 153, 21, 122, 28, 176, 248, 108, 22, 242, 239, 179, 106, 175, 85, 65, 214, 90]);
      let keyGen = cryptoFramework.createAsyKeyGenerator('X25519');
      // Public-private key pair A passed in externally
      let keyPairA = await keyGen.convertKey({ data: pubKeyArray }, { data: priKeyArray });
      // Public-private key pair B generated internally
      let keyPairB = await keyGen.generateKeyPair();
      let keyAgreement = cryptoFramework.createKeyAgreement('X25519');
      // Perform key agreement using A's public key and B's private key.
      let secret1 = await keyAgreement.generateSecret(keyPairB.priKey, keyPairA.pubKey);
      // Perform key agreement using A's private key and B's public key.
      let secret2 = await keyAgreement.generateSecret(keyPairA.priKey, keyPairB.pubKey);
      // The results of the two agreements should be consistent.
      if (secret1.data.toString() === secret2.data.toString()) {
        console.info('x25519 result: success.');
        console.info('x25519 output: ' + secret1.data);
      } else {
        console.error('x25519 result is not equal.');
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
  
  function x25519Sync() {
    try {
      // Assume this public/private key pair data is passed in externally.
      let pubKeyArray =
        new Uint8Array([48, 42, 48, 5, 6, 3, 43, 101, 110, 3, 33, 0, 36, 98, 216, 106, 74, 99, 179, 203, 81, 145, 147,
          101, 139, 57, 74, 225, 119, 196, 207, 0, 50, 232, 93, 147, 188, 21, 225, 228, 54, 251, 230, 52]);
      let priKeyArray =
        new Uint8Array([48, 46, 2, 1, 0, 48, 5, 6, 3, 43, 101, 110, 4, 34, 4, 32, 112, 65, 156, 73, 65, 89, 183, 39, 119,
          229, 110, 12, 192, 237, 186, 153, 21, 122, 28, 176, 248, 108, 22, 242, 239, 179, 106, 175, 85, 65, 214, 90]);
      let keyGen = cryptoFramework.createAsyKeyGenerator('X25519');
      // Public/private key pair A passed in externally.
      let keyPairA = keyGen.convertKeySync({ data: pubKeyArray }, { data: priKeyArray });
      // Public/private key pair B generated internally.
      let keyPairB = keyGen.generateKeyPairSync();
      let keyAgreement = cryptoFramework.createKeyAgreement('X25519');
      // Use A's public key and B's private key for key agreement.
      let secret1 = keyAgreement.generateSecretSync(keyPairB.priKey, keyPairA.pubKey);
      // Use A's private key and B's public key for key agreement.
      let secret2 = keyAgreement.generateSecretSync(keyPairA.priKey, keyPairB.pubKey);
      // The results of the two agreements should be consistent.
      if (secret1.data.toString() === secret2.data.toString()) {
        console.info('x25519 result: success.');
        console.info('x25519 output: ' + secret1.data);
      } else {
        console.error('x25519 result is not equal.');
      }
    } catch (err) {
      let e: BusinessError = err as BusinessError;
      console.error(`call failed: errCode: ${e.code}, errMsg: ${e.message}`);
    }
  }
  ```

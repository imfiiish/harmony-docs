---
title: "Key Agreement Using DH (ArkTS)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/crypto-key-agreement-using-dh
fileName: crypto-key-agreement-using-dh
lang: en
section: "Guides and API references > Guides > System > Security > Crypto Architecture Kit > Key Agreement"
updated: "2026-12-02 11:53:17"
---
# Key Agreement Using DH (ArkTS)

For details about the algorithm specifications, see [DH](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/crypto-key-agreement-overview#dh).

#### How to Develop

1. Call [cryptoFramework.createAsyKeyGenerator](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-cryptoframework#cryptoframeworkcreateasykeygenerator) and [AsyKeyGenerator.generateKeyPair](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-cryptoframework#generatekeypair-1) to generate an asymmetric key pair (**KeyPair**) that uses the DH key algorithm and the well-known security prime group modp1536.
  To learn how to generate a DH asymmetric key, refer to the following example and also see [Asymmetric Key Generation and Conversion Specifications: DH](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/crypto-key-generation-conversion#dh) and [Randomly Generating an Asymmetric Key Pair](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/crypto-generate-asym-key-pair-randomly). Note that the referenced documents may differ from the current example in input parameters.
2. Call [cryptoFramework.createKeyAgreement](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-cryptoframework#cryptoframeworkcreatekeyagreement) with the string parameter **'DH_modp1536'** to create a key agreement (**KeyAgreement**) that uses the DH key algorithm and the well-known security prime group modp1536.
3. Call [KeyAgreement.generateSecret](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-cryptoframework#generatesecret-1) to perform key agreement with the specified private key (**KeyPair.priKey**) and public key (**KeyPair.pubKey**), and return the shared secret.

- Example (using asynchronous APIs):
  ```
  import { cryptoFramework } from '@kit.CryptoArchitectureKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  
  async function dhAwait() {
    try {
      let keyGen = cryptoFramework.createAsyKeyGenerator('DH_modp1536');
      // Randomly generate key pair A.
      let keyPairA = await keyGen.generateKeyPair();
      // Randomly generate key pair B with the same specifications.
      let keyPairB = await keyGen.generateKeyPair();
      let keyAgreement = cryptoFramework.createKeyAgreement('DH_modp1536');
      // Perform key agreement using A's public key and B's private key.
      let secret1 = await keyAgreement.generateSecret(keyPairB.priKey, keyPairA.pubKey);
      // Perform key agreement using A's private key and B's public key.
      let secret2 = await keyAgreement.generateSecret(keyPairA.priKey, keyPairB.pubKey);
      // The results of the two agreements should be identical.
      if (secret1.data.toString() === secret2.data.toString()) {
        console.info('DH result: success.');
        console.info('DH output: ' + secret1.data);
      } else {
        console.error('DH result is not equal.');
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
  
  function dhSync() {
    try {
      let keyGen = cryptoFramework.createAsyKeyGenerator('DH_modp1536');
      // Randomly generate key pair A.
      let keyPairA = keyGen.generateKeyPairSync();
      // Randomly generate key pair B with the same specifications.
      let keyPairB = keyGen.generateKeyPairSync();
      let keyAgreement = cryptoFramework.createKeyAgreement('DH_modp1536');
      // Perform key agreement using A's public key and B's private key.
      let secret1 = keyAgreement.generateSecretSync(keyPairB.priKey, keyPairA.pubKey);
      // Perform key agreement using A's private key and B's public key.
      let secret2 = keyAgreement.generateSecretSync(keyPairA.priKey, keyPairB.pubKey);
      // The results of the two agreements should be identical.
      if (secret1.data.toString() === secret2.data.toString()) {
        console.info('DH result: success.');
        console.info('DH output: ' + secret1.data);
      } else {
        console.error('DH result is not equal.');
      }
    } catch (err) {
      let e: BusinessError = err as BusinessError;
      console.error(`call failed: errCode: ${e.code}, errMsg: ${e.message}`);
    }
  }
  ```

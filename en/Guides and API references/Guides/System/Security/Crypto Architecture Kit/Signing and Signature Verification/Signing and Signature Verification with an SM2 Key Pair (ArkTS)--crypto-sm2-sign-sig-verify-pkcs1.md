---
title: "Signing and Signature Verification with an SM2 Key Pair (ArkTS)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/crypto-sm2-sign-sig-verify-pkcs1
fileName: crypto-sm2-sign-sig-verify-pkcs1
lang: en
section: "Guides and API references > Guides > System > Security > Crypto Architecture Kit > Signing and Signature Verification"
updated: "2026-12-02 11:53:18"
---
# Signing and Signature Verification with an SM2 Key Pair (ArkTS)

For details about the algorithm specifications, see [SM2](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/crypto-sign-sig-verify-overview#sm2).

**Signing**

1. Call [cryptoFramework.createAsyKeyGenerator](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-cryptoframework#cryptoframeworkcreateasykeygenerator) and [AsyKeyGenerator.generateKeyPair](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-cryptoframework#generatekeypair-1) to generate a 256-bit key pair (**KeyPair**) using SM2.
  To generate an SM2 asymmetric key pair, refer to the example below, and also see [Asymmetric Key Generation and Conversion Specifications: SM2](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/crypto-key-generation-conversion#sm2) and [Randomly Generating an Asymmetric Key Pair](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/crypto-generate-asym-key-pair-randomly). Note that the reference documents may differ in input parameters from the current example.
2. Call [cryptoFramework.createSign](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-cryptoframework#cryptoframeworkcreatesign) with the string parameter **'SM2_256|SM3'** to create a **Sign** instance. The key type is **SM2_256**, and the MD algorithm is **SM3**.
3. Call [Sign.init](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-cryptoframework#init-3) to initialize the **Sign** instance with the private key (**PriKey**).
4. Call [Sign.update](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-cryptoframework#update-3) to pass in the data to be signed. Currently, the amount of data to be passed in by a single **update()** is not limited. You can determine how to pass in data based on the data size.
5. Call [Sign.sign](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-cryptoframework#sign-1) to generate a signature.

**Signature Verification**

1. Call [cryptoFramework.createVerify](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-cryptoframework#cryptoframeworkcreateverify) with the string parameter **'SM2_256|SM3'** to create a **Verify** instance. The key type is **SM2_256**, and MD algorithm is **SM3**.
2. Call [Verify.init](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-cryptoframework#init-5) to initialize the **Verify** instance using the public key (**PubKey**).
3. Call [Verify.update](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-cryptoframework#update-5) to pass in the data to be verified. Currently, the amount of data to be passed in by a single **update()** is not limited. You can determine how to pass in data based on the data size.
4. Call [Verify.verify](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-cryptoframework#verify-1) to verify the data signature.

- Example (using asynchronous APIs):
  ```
  import { cryptoFramework } from '@kit.CryptoArchitectureKit';
  import { buffer } from '@kit.ArkTS';
  
  // The complete plaintext is split into input1 and input2.
  let input1: cryptoFramework.DataBlob = { data: new Uint8Array(buffer.from('This is Sign test plan1', 'utf-8').buffer) };
  let input2: cryptoFramework.DataBlob = { data: new Uint8Array(buffer.from('This is Sign test plan2', 'utf-8').buffer) };
  
  async function signMessagePromise(priKey: cryptoFramework.PriKey) {
    let signAlg = 'SM2_256|SM3';
    let signer = cryptoFramework.createSign(signAlg);
    await signer.init(priKey);
    await signer.update(input1); // If the plaintext is short, you can use sign() to pass in the full data at a time.
    let signData = await signer.sign(input2);
    return signData;
  }
  
  async function verifyMessagePromise(signMessageBlob: cryptoFramework.DataBlob, pubKey: cryptoFramework.PubKey) {
    let verifyAlg = 'SM2_256|SM3';
    let verifier = cryptoFramework.createVerify(verifyAlg);
    await verifier.init(pubKey);
    await verifier.update(input1); // If the plaintext is short, you can use verify() to pass in the full data at a time.
    let res = await verifier.verify(input2, signMessageBlob);
    console.info('verify result = ' + res);
    return res;
  }
  
  async function main() {
    let keyGenAlg = 'SM2_256';
    let generator = cryptoFramework.createAsyKeyGenerator(keyGenAlg);
    let keyPair = await generator.generateKeyPair();
    let signData = await signMessagePromise(keyPair.priKey);
    let verifyResult = await verifyMessagePromise(signData, keyPair.pubKey);
    if (verifyResult === true) {
      console.info('verify result: success.');
    } else {
      console.error('verify result: failed.');
    }
  }
  ```
- Example (using synchronous APIs):
  ```
  import { cryptoFramework } from '@kit.CryptoArchitectureKit';
  import { buffer } from '@kit.ArkTS';
  
  // The complete plaintext is split into input1 and input2.
  let input1: cryptoFramework.DataBlob = { data: new Uint8Array(buffer.from('This is Sign test plan1', 'utf-8').buffer) };
  let input2: cryptoFramework.DataBlob = { data: new Uint8Array(buffer.from('This is Sign test plan2', 'utf-8').buffer) };
  
  function signMessageSync(priKey: cryptoFramework.PriKey) {
    let signAlg = 'SM2_256|SM3';
    let signer = cryptoFramework.createSign(signAlg);
    signer.initSync(priKey);
    signer.updateSync(input1); // If the plaintext is short, you can use sign() to pass in the full data at a time.
    let signData = signer.signSync(input2);
    return signData;
  }
  
  function verifyMessageSync(signMessageBlob: cryptoFramework.DataBlob, pubKey: cryptoFramework.PubKey) {
    let verifyAlg = 'SM2_256|SM3';
    let verifier = cryptoFramework.createVerify(verifyAlg);
    verifier.initSync(pubKey);
    verifier.updateSync(input1); // If the plaintext is short, you can use verify() to pass in the full data at a time.
    let res = verifier.verifySync(input2, signMessageBlob);
    console.info('verify result = ' + res);
    return res;
  }
  
  function main() {
    let keyGenAlg = 'SM2_256';
    let generator = cryptoFramework.createAsyKeyGenerator(keyGenAlg);
    let keyPair = generator.generateKeyPairSync();
    let signData = signMessageSync(keyPair.priKey);
    let verifyResult = verifyMessageSync(signData, keyPair.pubKey);
    if (verifyResult === true) {
      console.info('verify result: success.');
    } else {
      console.error('verify result: failed.');
    }
  }
  ```

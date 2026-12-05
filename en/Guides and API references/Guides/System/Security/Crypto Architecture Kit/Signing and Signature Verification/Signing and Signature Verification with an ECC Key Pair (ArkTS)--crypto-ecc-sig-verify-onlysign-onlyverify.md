---
title: "Signing and Signature Verification with an ECC Key Pair (ArkTS)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/crypto-ecc-sig-verify-onlysign-onlyverify
fileName: crypto-ecc-sig-verify-onlysign-onlyverify
lang: en
section: "Guides and API references > Guides > System > Security > Crypto Architecture Kit > Signing and Signature Verification"
updated: "2026-12-02 11:53:17"
---
# Signing and Signature Verification with an ECC Key Pair (ArkTS)

#### OnlySign and OnlyVerify Modes

Signature verification supports the **OnlySign** and **OnlyVerify** mode since API version 26.0.0. For details about the algorithm specifications, see [ECDSA](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/crypto-sign-sig-verify-overview#ecdsa).

**Signing**

1. Call [cryptoFramework.createMd](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-cryptoframework#cryptoframeworkcreatemd) with the digest algorithm **SHA1** to create a message digest (**Md**) instance.
2. Call [Md.update](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-cryptoframework#update-6) to pass a custom message to perform digest update calculation. There is not limit on the size of data to be passed in a single update.
3. Call [Md.digest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-cryptoframework#digest) to obtain the digest calcuation result.
4. Call [cryptoFramework.createAsyKeyGenerator](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-cryptoframework#cryptoframeworkcreateasykeygenerator) and [AsyKeyGenerator.generateKeyPair](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-cryptoframework#generatekeypair-1) to generate an asymmetric key object (KeyPair), which includes a public key (**PubKey**) and a private key (**PriKey**). The key algorithm is **ECC** and curve type is **ECC224**.
  To generate an ECC asymmetric key, you can refer to the example below and read it together with [Asymmetric Key Generation and Conversion Specifications: ECC](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/crypto-key-generation-conversion#ecc) and [Randomly Generating an Asymmetric Key Pair](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/crypto-generate-asym-key-pair-randomly). The referenced documents may differ from the current example in input parameters. Pay attention to the differences when reading.
5. Call [cryptoFramework.createSign](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-cryptoframework#cryptoframeworkcreatesign) with the string parameter **'ECC|SHA1|OnlySign'** to create a **Sign** instance. The asymmetric key type is **ECC**, digest algorithm is **SHA1**, and signature mode is **OnlySign**.
6. Call [Sign.init](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-cryptoframework#init-3) to initialize the **Sign** instance with the private key (**PriKey**).
7. Call [Sign.sign](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-cryptoframework#sign-1) to generate a digest signature.

**Signature Verification**

1. Call [cryptoFramework.createVerify](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-cryptoframework#cryptoframeworkcreateverify) with the string parameter **'ECC|SHA1|OnlyVerify'** to create a **Verify** instance. The asymmetric key type is **ECC**, digest algorithm is **SHA1**, and signature verification mode is **OnlyVerify**.
2. Call [Verify.init](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-cryptoframework#init-5) to initialize the **Verify** instance using the public key (**PubKey**).
3. Call [Verify.verify](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-cryptoframework#verify-1) to verify the digest signature.

- Example (using asynchronous APIs):
  ```
  import { cryptoFramework } from '@kit.CryptoArchitectureKit';
  import { buffer } from '@kit.ArkTS';
  
  async function signMessagePromise(priKey: cryptoFramework.PriKey, digestBlob: cryptoFramework.DataBlob) {
    let signAlg = 'ECC|SHA1|OnlySign';
    let signer = cryptoFramework.createSign(signAlg);
    await signer.init(priKey);
    let signData = await signer.sign(digestBlob);
    return signData;
  }
  
  async function verifyMessagePromise(digestBlob: cryptoFramework.DataBlob, signMessageBlob: cryptoFramework.DataBlob,
    pubKey: cryptoFramework.PubKey) {
    let verifyAlg = 'ECC|SHA1|OnlyVerify';
    let verifier = cryptoFramework.createVerify(verifyAlg);
    await verifier.init(pubKey);
    let res = await verifier.verify(digestBlob, signMessageBlob);
    console.info('verify result: ' + res);
    return res;
  }
  
  async function main() {
    let messageData: cryptoFramework.DataBlob =
      { data: new Uint8Array(buffer.from('This is ecc onlySign test', 'utf-8').buffer) };
    // First use Md to calculate the SHA1 digest (20 bytes).
    let md = cryptoFramework.createMd('SHA1');
    await md.update(messageData);
    let digestBlob = await md.digest();
    let keyGenAlg = 'ECC224';
    let generator = cryptoFramework.createAsyKeyGenerator(keyGenAlg);
    let keyPair = await generator.generateKeyPair();
    let signData = await signMessagePromise(keyPair.priKey, digestBlob);
    let verifyResult = await verifyMessagePromise(digestBlob, signData, keyPair.pubKey);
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
  
  function signMessageSync(priKey: cryptoFramework.PriKey, digestBlob: cryptoFramework.DataBlob) {
    let signAlg = 'ECC|SHA1|OnlySign';
    let signer = cryptoFramework.createSign(signAlg);
    signer.initSync(priKey);
    let signData = signer.signSync(digestBlob);
    return signData;
  }
  
  function verifyMessageSync(digestBlob: cryptoFramework.DataBlob, signMessageBlob: cryptoFramework.DataBlob,
    pubKey: cryptoFramework.PubKey) {
    let verifyAlg = 'ECC|SHA1|OnlyVerify';
    let verifier = cryptoFramework.createVerify(verifyAlg);
    verifier.initSync(pubKey);
    let res = verifier.verifySync(digestBlob, signMessageBlob);
    console.info('verify result: ' + res);
    return res;
  }
  
  function main() {
    let messageData: cryptoFramework.DataBlob =
      { data: new Uint8Array(buffer.from('This is ecc onlySign test', 'utf-8').buffer) };
    let md = cryptoFramework.createMd('SHA1');
    md.updateSync(messageData);
    let digestBlob = md.digestSync();
    let keyGenAlg = 'ECC224';
    let generator = cryptoFramework.createAsyKeyGenerator(keyGenAlg);
    let keyPair = generator.generateKeyPairSync();
    let signData = signMessageSync(keyPair.priKey, digestBlob);
    let verifyResult = verifyMessageSync(digestBlob, signData, keyPair.pubKey);
    if (verifyResult === true) {
      console.info('verify result: success.');
    } else {
      console.error('verify result: failed.');
    }
  }
  ```

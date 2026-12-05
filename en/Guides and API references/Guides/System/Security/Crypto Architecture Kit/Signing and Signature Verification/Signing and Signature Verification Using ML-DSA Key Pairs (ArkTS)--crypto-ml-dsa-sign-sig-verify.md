---
title: "Signing and Signature Verification Using ML-DSA Key Pairs (ArkTS)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/crypto-ml-dsa-sign-sig-verify
fileName: crypto-ml-dsa-sign-sig-verify
lang: en
section: "Guides and API references > Guides > System > Security > Crypto Architecture Kit > Signing and Signature Verification"
updated: "2026-12-02 11:53:21"
---
# Signing and Signature Verification Using ML-DSA Key Pairs (ArkTS)

Starting from API version 26.0.0, the signing and signature verification operations support the ML-DSA algorithm. For algorithm specifications, see [Signature Verification Algorithm Specifications: ML-DSA](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/crypto-sign-sig-verify-overview#ml-dsa).

**Signing**

1. Call [cryptoFramework.createAsyKeyGenerator](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-cryptoframework#cryptoframeworkcreateasykeygenerator) and [AsyKeyGenerator.generateKeyPair](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-cryptoframework#generatekeypair-1) to generate a key pair (**KeyPair**) with the asymmetric key algorithm ML-DSA.
2. Call [cryptoFramework.createSign](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-cryptoframework#cryptoframeworkcreatesign) with the string parameter **ML-DSA** to create a **Sign** instance of the ML-DSA asymmetric key type for performing signing operations.
3. (Optional) Call [Sign.setSignSpec](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-cryptoframework#setsignspec) to set ML-DSA signature parameters, such as deterministic signature (**ML_DSA_DETERMINISTIC_BOOL**), external μ hash mode (**ML_DSA_MU_BOOL**), or context string (**ML_DSA_CONTEXT_UINT8ARR**). When the external μ hash mode (**ML_DSA_MU_BOOL**) is set to **true**, the context string (**ML_DSA_CONTEXT_UINT8ARR**) is invalid.
4. Call [Sign.init](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-cryptoframework#init-3) to initialize the **Sign** instance with the private key (**PriKey**).
  The ML-DSA signature algorithm does not support the update API.
5. Call [Sign.sign](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-cryptoframework#sign-1) to generate a data signature.

**Signature Verification**

1. Call [cryptoFramework.createVerify](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-cryptoframework#cryptoframeworkcreateverify) with the string parameter **'ML-DSA'** to create a **Verify** instance of the ML-DSA asymmetric key type for signature verification.
2. (Optional) Call [Verify.setVerifySpec](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-cryptoframework#setverifyspec) to set ML-DSA verification parameters, such as the external μ hash mode (**ML_DSA_MU_BOOL**) or the context string (**ML_DSA_CONTEXT_UINT8ARR**). The verification parameters must be consistent with the signing parameters. The deterministic signature parameter (**ML_DSA_DETERMINISTIC_BOOL**) is not required during verification.
3. Call [Verify.init](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-cryptoframework#init-5) to initialize the **Verify** instance with the public key (**PubKey**).
  The ML-DSA verification algorithm does not support the **update** API.
4. Call [Verify.verify](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-cryptoframework#verify-1) to verify the signature of the data.

- Asynchronous method example:
  ```
  import { cryptoFramework } from '@kit.CryptoArchitectureKit';
  import { buffer } from '@kit.ArkTS';
  import { BusinessError } from '@kit.BasicServicesKit';
  
  let input: cryptoFramework.DataBlob = { data: new Uint8Array(buffer.from('This is Sign test plan', 'utf-8').buffer) };
  let context: Uint8Array = new Uint8Array(buffer.from('test', 'utf-8').buffer);
  
  async function signMessagePromise(priKey: cryptoFramework.PriKey) {
    let signer = cryptoFramework.createSign('ML-DSA');
    signer.setSignSpec(cryptoFramework.SignSpecItem.ML_DSA_DETERMINISTIC_BOOL, true);
    signer.setSignSpec(cryptoFramework.SignSpecItem.ML_DSA_CONTEXT_UINT8ARR, context);
    await signer.init(priKey);
    let signData = await signer.sign(input);
    return signData;
  }
  
  async function verifyMessagePromise(signMessageBlob: cryptoFramework.DataBlob, pubKey: cryptoFramework.PubKey) {
    let verifier = cryptoFramework.createVerify('ML-DSA');
    verifier.setVerifySpec(cryptoFramework.SignSpecItem.ML_DSA_CONTEXT_UINT8ARR, context);
    await verifier.init(pubKey);
    let res = await verifier.verify(input, signMessageBlob);
    console.info('verify result: ' + res);
    return res;
  }
  
  async function main() {
    try {
      let generator = cryptoFramework.createAsyKeyGenerator('ML-DSA-87');
      let keyPair = await generator.generateKeyPair();
      let signData = await signMessagePromise(keyPair.priKey);
      let verifyResult = await verifyMessagePromise(signData, keyPair.pubKey);
      if (verifyResult === true) {
        console.info('verify result: success.');
        return 'Success';
      } else {
        console.error('verify result: failed.');
        return 'Fail';
      }
    } catch (error) {
      let e: BusinessError = error as BusinessError;
      console.error(`verify failed: errCode: ${e.code}, errMessage: ${e.message}`);
      return 'Fail';
    }
  }
  ```
- Synchronous method example:
  ```
  import { cryptoFramework } from '@kit.CryptoArchitectureKit';
  import { buffer } from '@kit.ArkTS';
  import { BusinessError } from '@kit.BasicServicesKit';
  
  let input: cryptoFramework.DataBlob = { data: new Uint8Array(buffer.from('This is Sign test plan', 'utf-8').buffer) };
  let context: Uint8Array = new Uint8Array(buffer.from('test', 'utf-8').buffer);
  
  function signMessageSync(priKey: cryptoFramework.PriKey) {
    let signer = cryptoFramework.createSign('ML-DSA');
    signer.setSignSpec(cryptoFramework.SignSpecItem.ML_DSA_DETERMINISTIC_BOOL, true);
    signer.setSignSpec(cryptoFramework.SignSpecItem.ML_DSA_CONTEXT_UINT8ARR, context);
    signer.initSync(priKey);
    let signData = signer.signSync(input);
    return signData;
  }
  
  function verifyMessageSync(signMessageBlob: cryptoFramework.DataBlob, pubKey: cryptoFramework.PubKey) {
    let verifier = cryptoFramework.createVerify('ML-DSA');
    verifier.setVerifySpec(cryptoFramework.SignSpecItem.ML_DSA_CONTEXT_UINT8ARR, context);
    verifier.initSync(pubKey);
    let res = verifier.verifySync(input, signMessageBlob);
    console.info('verify result: ' + res);
    return res;
  }
  
  function main() {
    try {
      let generator = cryptoFramework.createAsyKeyGenerator('ML-DSA-87');
      let keyPair = generator.generateKeyPairSync();
      let signData = signMessageSync(keyPair.priKey);
      let verifyResult = verifyMessageSync(signData, keyPair.pubKey);
      if (verifyResult === true) {
        console.info('verify result: success.');
        return 'Success';
      } else {
        console.error('verify result: failed.');
        return 'Fail';
      }
    } catch (error) {
      let e: BusinessError = error as BusinessError;
      console.error(`verify failed: errCode: ${e.code}, errMessage: ${e.message}`);
      return 'Fail';
    }
  }
  ```

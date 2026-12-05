---
title: "Key Derivation Using X963KDF (ArkTS)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/crypto-key-derivation-using-x963kdf
fileName: crypto-key-derivation-using-x963kdf
lang: en
section: "Guides and API references > Guides > System > Security > Crypto Architecture Kit > Key Derivation"
updated: "2026-12-02 11:53:19"
---
# Key Derivation Using X963KDF (ArkTS)

Starting from API version 22, the algorithm library supports key derivation operations using this algorithm.

For details about the corresponding algorithm specifications, see [X963KDF](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/crypto-key-derivation-overview#x963kdf).

#### How to Develop

1. Create an [X963KdfSpec](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-cryptoframework#x963kdfspec22) object and use it as a parameter for key derivation.
  **X963KdfSpec** is a child class of [KdfSpec](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-cryptoframework#kdfspec11). You need to specify the following:
  - **algName**: algorithm to use, which is **'X963Kdf'**.
  - **key**: original key material.
    If the string type is used, pass in the data used for key derivation instead of the string type such as HexString or Base64. In addition, ensure that the string is encoded in UTF-8 format. Otherwise, the derived key may be different from what you expected.
  - **info**: optional context and app-related information, which can be empty and is used to expand short keys.
  - **keySize**: length of the key to derive, in bytes. The value must be a positive integer.
2. Call [cryptoFramework.createKdf](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-cryptoframework#cryptoframeworkcreatekdf11) with the string parameter **'X963KDF|SHA256'** to create a **Kdf** object. The key derivation algorithm is **X963KDF**, and HMAC algorithm is **SHA256**.
3. Call [Kdf.generateSecret](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-cryptoframework#generatesecret11) with the **X963KdfSpec** object to generate a derived key.
  The following table lists how **Kdf.generateSecret** delivers the return value.
  | Name | Return Mode |
  | --- | --- |
  | generateSecret(params: KdfSpec, callback: AsyncCallback<DataBlob>): void | This API uses an asynchronous callback to return the result. |
  | generateSecret(params: KdfSpec): Promise<DataBlob> | This API uses a promise to return the result. |
  | generateSecretSync(params: KdfSpec): DataBlob | This API returns the result synchronously. |

- Return the result using **await**:
  ```
  import { cryptoFramework } from '@kit.CryptoArchitectureKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  import { buffer } from '@kit.ArkTS';
  
  async function kdfAwait() {
    try {
      let keyData = new Uint8Array(buffer.from('012345678901234567890123456789', 'utf-8').buffer);
      let infoData = new Uint8Array(buffer.from('infostring', 'utf-8').buffer);
      let spec: cryptoFramework.X963KdfSpec = {
        algName: 'X963KDF',
        key: keyData,
        info: infoData,
        keySize: 32
      };
      let kdf = cryptoFramework.createKdf('X963KDF|SHA256');
      let secret = await kdf.generateSecret(spec);
      console.info('key derivation output: ' + secret.data);
    } catch (err) {
      let e: BusinessError = err as BusinessError;
      console.error(`call failed: errCode: ${e.code}, errMsg: ${e.message}`);
    }
  }
  ```
- Return the result using a promise:
  ```
  import { cryptoFramework } from '@kit.CryptoArchitectureKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  import { buffer } from '@kit.ArkTS';
  
  function kdfPromise() {
    let keyData = new Uint8Array(buffer.from('012345678901234567890123456789', 'utf-8').buffer);
    let infoData = new Uint8Array(buffer.from('infostring', 'utf-8').buffer);
    let spec: cryptoFramework.X963KdfSpec = {
      algName: 'X963KDF',
      key: keyData,
      info: infoData,
      keySize: 32
    };
    let kdf = cryptoFramework.createKdf('X963KDF|SHA256');
    let kdfPromise = kdf.generateSecret(spec);
    kdfPromise.then((secret) => {
      console.info('key derivation output: ' + secret.data);
    }).catch((error: BusinessError) => {
      console.error(`key derivation failed: errCode: ${error.code}, message: ${error.message}`);
    });
  }
  ```
- Return the result synchronously:
  ```
  import { cryptoFramework } from '@kit.CryptoArchitectureKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  import { buffer } from '@kit.ArkTS';
  
  function kdfSync() {
    try {
      let keyData = new Uint8Array(buffer.from('012345678901234567890123456789', 'utf-8').buffer);
      let infoData = new Uint8Array(buffer.from('infostring', 'utf-8').buffer);
      let spec: cryptoFramework.X963KdfSpec = {
        algName: 'X963KDF',
        key: keyData,
        info: infoData,
        keySize: 32
      };
      let kdf = cryptoFramework.createKdf('X963KDF|SHA256');
      let secret = kdf.generateSecretSync(spec);
      console.info('[Sync]key derivation output: ' + secret.data);
    } catch (err) {
      let e: BusinessError = err as BusinessError;
      console.error(`call failed: errCode: ${e.code}, errMsg: ${e.message}`);
    }
  }
  ```

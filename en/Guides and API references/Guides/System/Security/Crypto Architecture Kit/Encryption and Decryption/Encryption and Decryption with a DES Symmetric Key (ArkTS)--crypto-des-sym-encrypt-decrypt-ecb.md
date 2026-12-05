---
title: "Encryption and Decryption with a DES Symmetric Key (ArkTS)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/crypto-des-sym-encrypt-decrypt-ecb
fileName: crypto-des-sym-encrypt-decrypt-ecb
lang: en
section: "Guides and API references > Guides > System > Security > Crypto Architecture Kit > Encryption and Decryption"
updated: "2026-12-02 11:53:11"
---
# Encryption and Decryption with a DES Symmetric Key (ArkTS)

For details about the algorithm specifications, see [DES](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/crypto-encryption-decryption#des).

#### Encrypting and Decrypting with DES Symmetric Key (ECB Mode)

**Encryption**

1. Call [cryptoFramework.createSymKeyGenerator](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-cryptoframework#cryptoframeworkcreatesymkeygenerator) and [SymKeyGenerator.convertKey](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-cryptoframework#convertkey-1) to generate a 64-bit DES symmetric key (**SymKey**).
  To generate a DES symmetric key, refer to the following example, together with [DES](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/crypto-key-generation-conversion#des) and [Converting Binary Data into a Symmetric Key](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/crypto-convert-binary-data-to-sym-key). Note that the referenced documents may differ from the current example in input parameters. Pay attention to these differences when reading.
2. Call [cryptoFramework.createCipher](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-cryptoframework#cryptoframeworkcreatecipher) with the string parameter **'DES64|ECB|PKCS7'** to create a **Cipher** instance for encryption. The key type is **DES64**, block cipher mode is **ECB**, and the padding mode is **PKCS7**.
3. Call [Cipher.init](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-cryptoframework#init-1) to initialize the **Cipher** instance. Specifically, set the mode to **cryptoFramework.CryptoMode.ENCRYPT_MODE** (encryption) and key to **SymKey** (the key used for encryption).
  If ECB mode is used, pass in **null**.
4. Call [Cipher.update](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-cryptoframework#update-1) to pass in the data to be encrypted (plaintext).
  - If a small amount of data is to be encrypted, you can use Cipher.doFinal immediately after Cipher.init.
  - If a large amount of data is to be encrypted, you can call Cipher.update multiple times to pass in the data by segment.
  - You can determine the method to use based on the data size. For example, if the data exceeds 20 bytes, use update.
5. Call [Cipher.doFinal](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-cryptoframework#dofinal-1) to obtain the encrypted data.
  - If data has been passed in by Cipher.update, pass in null in the data parameter of Cipher.doFinal.
  - The output of Cipher.doFinal may be null. To avoid exceptions, always check whether the result is null before accessing specific data.

**Decryption**

1. Call [cryptoFramework.createCipher](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-cryptoframework#cryptoframeworkcreatecipher) with the string parameter **'DES64|ECB|PKCS7'** to create a **Cipher** instance for decryption. The key type is **DES64**, block cipher mode is **ECB**, and the padding mode is **PKCS7**.
2. Call [Cipher.init](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-cryptoframework#init-1) to initialize the **Cipher** instance. Specifically, set the mode to **cryptoFramework.CryptoMode.DECRYPT_MODE** (decryption) and key to **SymKey** (the key used for decryption). If ECB mode is used, pass in **null**.
3. Call [Cipher.update](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-cryptoframework#update-1) to pass in the data to be decrypted (ciphertext).
4. Call [Cipher.doFinal](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-cryptoframework#dofinal-1) to obtain the decrypted data.

If DES decryption fails with error code 17630001, see [DES/3DES Decryption doFinal Failure](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-crypto-framework#failed-to-call-dofinal-during-decryption-using-des3des).

- Example (using asynchronous APIs):
  ```
  import { cryptoFramework } from '@kit.CryptoArchitectureKit';
  import { buffer } from '@kit.ArkTS';
  import { BusinessError } from '@kit.BasicServicesKit';
  
  // Encrypt the message.
  async function encryptMessagePromise(symKey: cryptoFramework.SymKey, plainText: cryptoFramework.DataBlob) {
    let cipher = cryptoFramework.createCipher('DES64|ECB|PKCS7');
    await cipher.init(cryptoFramework.CryptoMode.ENCRYPT_MODE, symKey, null);
    let encryptData = await cipher.doFinal(plainText);
    return encryptData;
  }
  
  // Decrypt the message.
  async function decryptMessagePromise(symKey: cryptoFramework.SymKey, cipherText: cryptoFramework.DataBlob) {
    let decoder = cryptoFramework.createCipher('DES64|ECB|PKCS7');
    await decoder.init(cryptoFramework.CryptoMode.DECRYPT_MODE, symKey, null);
    let decryptData = await decoder.doFinal(cipherText);
    return decryptData;
  }
  
  async function genSymKeyByData(symKeyData: Uint8Array) {
    let symKeyBlob: cryptoFramework.DataBlob = { data: symKeyData };
    let symGenerator = cryptoFramework.createSymKeyGenerator('DES64');
    let symKey = await symGenerator.convertKey(symKeyBlob);
    console.info('convertKey result: success.');
    return symKey;
  }
  
  async function main() {
    try {
      let keyData = new Uint8Array([238, 249, 61, 55, 128, 220, 183, 224]);
      let symKey = await genSymKeyByData(keyData);
      let message = 'This is a test';
      let plainText: cryptoFramework.DataBlob = { data: new Uint8Array(buffer.from(message, 'utf-8').buffer) };
      let encryptText = await encryptMessagePromise(symKey, plainText);
      let decryptText = await decryptMessagePromise(symKey, encryptText);
      if (plainText.data.toString() === decryptText.data.toString()) {
        console.info('decrypt ok.');
        console.info('decrypt plainText: ' + buffer.from(decryptText.data).toString('utf-8'));
      } else {
        console.error('decrypt failed.');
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
  import { buffer } from '@kit.ArkTS';
  import { BusinessError } from '@kit.BasicServicesKit';
  
  // Encrypt the message.
  function encryptMessage(symKey: cryptoFramework.SymKey, plainText: cryptoFramework.DataBlob) {
    let cipher = cryptoFramework.createCipher('DES64|ECB|PKCS7');
    cipher.initSync(cryptoFramework.CryptoMode.ENCRYPT_MODE, symKey, null);
    let encryptData = cipher.doFinalSync(plainText);
    return encryptData;
  }
  
  // Decrypt the message.
  function decryptMessage(symKey: cryptoFramework.SymKey, cipherText: cryptoFramework.DataBlob) {
    let decoder = cryptoFramework.createCipher('DES64|ECB|PKCS7');
    decoder.initSync(cryptoFramework.CryptoMode.DECRYPT_MODE, symKey, null);
    let decryptData = decoder.doFinalSync(cipherText);
    return decryptData;
  }
  
  function genSymKeyByData(symKeyData: Uint8Array) {
    let symKeyBlob: cryptoFramework.DataBlob = { data: symKeyData };
    let symGenerator = cryptoFramework.createSymKeyGenerator('DES64');
    let symKey = symGenerator.convertKeySync(symKeyBlob);
    console.info('convertKeySync result: success.');
    return symKey;
  }
  
  function main() {
    try {
      let keyData = new Uint8Array([238, 249, 61, 55, 128, 220, 183, 224]);
      let symKey = genSymKeyByData(keyData);
      let message = 'This is a test';
      let plainText: cryptoFramework.DataBlob = { data: new Uint8Array(buffer.from(message, 'utf-8').buffer) };
      let encryptText = encryptMessage(symKey, plainText);
      let decryptText = decryptMessage(symKey, encryptText);
      if (plainText.data.toString() === decryptText.data.toString()) {
        console.info('decrypt ok.');
        console.info('decrypt plainText: ' + buffer.from(decryptText.data).toString('utf-8'));
      } else {
        console.error('decrypt failed.');
      }
    } catch (err) {
      let e: BusinessError = err as BusinessError;
      console.error(`call failed: errCode: ${e.code}, errMsg: ${e.message}`);
    }
  }
  ```

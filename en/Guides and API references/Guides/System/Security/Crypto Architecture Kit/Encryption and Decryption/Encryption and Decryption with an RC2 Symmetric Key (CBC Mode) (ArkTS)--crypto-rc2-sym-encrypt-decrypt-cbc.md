---
title: "Encryption and Decryption with an RC2 Symmetric Key (CBC Mode) (ArkTS)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/crypto-rc2-sym-encrypt-decrypt-cbc
fileName: crypto-rc2-sym-encrypt-decrypt-cbc
lang: en
section: "Guides and API references > Guides > System > Security > Crypto Architecture Kit > Encryption and Decryption"
updated: "2026-12-02 11:53:22"
---
# Encryption and Decryption with an RC2 Symmetric Key (CBC Mode) (ArkTS)

The Crypto framework supports encryption and decryption with an RC2 symmetric key since API version 26.0.0.

For the corresponding algorithm specifications, see [Symmetric Key Encryption and Decryption Algorithm Specifications: RC2](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/crypto-encryption-decryption#rc2).

**Encryption**

1. Call [cryptoFramework.createSymKeyGenerator](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-cryptoframework#cryptoframeworkcreatesymkeygenerator), [SymKeyGenerator.generateSymKey](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-cryptoframework#generatesymkey-1), or [SymKeyGenerator.convertKey](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-cryptoframework#convertkey-1) to generate a symmetric key (SymKey) with the RC2 algorithm and a key length ranging from 8 bits to 1024 bits (for example, RC2_128).
  For details on how to generate an RC2 symmetric key, refer to the following example and also see [Symmetric Key Generation and Conversion Specifications: RC2](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/crypto-key-generation-conversion#rc2) and [Randomly Generating a Symmetric Key](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/crypto-generate-sym-key-randomly)/[Converting Binary Data to a Symmetric Key](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/crypto-convert-binary-data-to-sym-key). The referenced documents may differ from the current example in input parameters. Pay attention to these differences when reading.
2. Call [cryptoFramework.createCipher](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-cryptoframework#cryptoframeworkcreatecipher) with a string parameter (for example, **'RC2|CBC|PKCS7'**) to create a **Cipher** instance with the symmetric key type of RC2, the block mode of CBC, and the padding mode of PKCS7, which is used to perform encryption.
3. Call [Cipher.init](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-cryptoframework#init-1) to initialize the **Cipher** instance. Specifically, set the mode to **cryptoFramework.CryptoMode.ENCRYPT_MODE** (encryption), key to **SymKey** (the key for encryption), and parameter to **IvParamsSpec** (IV length: 8 bytes) corresponding to the CBC mode.
4. To encrypt a small amount of data, simply call [Cipher.doFinal](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-cryptoframework#dofinal-1).

**Decryption**

1. Call [cryptoFramework.createCipher](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-cryptoframework#cryptoframeworkcreatecipher) with a string parameter (for example, **'RC2|CBC|PKCS7'**) to create a **Cipher** instance with the symmetric key type of RC2, the block mode of CBC, and the padding mode of PKCS7, which is used to perform decryption.
2. Call [Cipher.init](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-cryptoframework#init-1) to initialize the **Cipher** instance. Specifically, set the mode to **cryptoFramework.CryptoMode.DECRYPT_MODE** (decryption), key to **SymKey** (the key for decryption), and parameter to **IvParamsSpec** corresponding to the CBC mode.
3. To decrypt a small amount of data, simply call [Cipher.doFinal](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-cryptoframework#dofinal-1).

- Example (using asynchronous APIs):
  ```
  import { cryptoFramework } from '@kit.CryptoArchitectureKit';
  import { buffer } from '@kit.ArkTS';
  
  function generateRandom(len: number) {
    let rand = cryptoFramework.createRandom();
    let generateRandSync = rand.generateRandomSync(len);
    return generateRandSync;
  }
  
  function genIvParamsSpec() {
    let ivBlob = generateRandom(8);
    let ivParamsSpec: cryptoFramework.IvParamsSpec = {
      algName: 'IvParamsSpec',
      iv: ivBlob
    };
    return ivParamsSpec;
  }
  
  let iv = genIvParamsSpec();
  
  // Encrypt the message.
  async function encryptMessagePromise(symKey: cryptoFramework.SymKey, plainText: cryptoFramework.DataBlob) {
    let cipher = cryptoFramework.createCipher('RC2|CBC|PKCS7');
    await cipher.init(cryptoFramework.CryptoMode.ENCRYPT_MODE, symKey, iv);
    let cipherData = await cipher.doFinal(plainText);
    return cipherData;
  }
  
  // Decrypt the message.
  async function decryptMessagePromise(symKey: cryptoFramework.SymKey, cipherText: cryptoFramework.DataBlob) {
    let decoder = cryptoFramework.createCipher('RC2|CBC|PKCS7');
    await decoder.init(cryptoFramework.CryptoMode.DECRYPT_MODE, symKey, iv);
    let decryptData = await decoder.doFinal(cipherText);
    return decryptData;
  }
  
  async function genSymKeyByData(symKeyData: Uint8Array) {
    let symKeyBlob: cryptoFramework.DataBlob = { data: symKeyData };
    let rc2Generator = cryptoFramework.createSymKeyGenerator('RC2');
    let symKey = await rc2Generator.convertKey(symKeyBlob);
    console.info('convertKey result: success.');
    return symKey;
  }
  
  async function rc2CBC() {
    try {
      let keyData = new Uint8Array([83, 217, 231, 76, 28, 113, 23, 219, 250, 71, 209, 210, 205, 97, 32, 159]);
      let symKey = await genSymKeyByData(keyData);
      let message = 'This is a test';
      let plainText: cryptoFramework.DataBlob = { data: new Uint8Array(buffer.from(message, 'utf-8').buffer) };
      let encryptText = await encryptMessagePromise(symKey, plainText);
      let decryptText = await decryptMessagePromise(symKey, encryptText);
      if (plainText.data.toString() === decryptText.data.toString()) {
        console.info('decrypt ok');
        console.info('decrypt plainText: ' + buffer.from(decryptText.data).toString('utf-8'));
      } else {
        console.error('decrypt failed');
      }
    } catch (error) {
      console.error(`RC2 CBC failed: errCode: ${error.code}, message: ${error.message}`);
    }
  }
  ```
- Example (using synchronous APIs):
  ```
  import { cryptoFramework } from '@kit.CryptoArchitectureKit';
  import { buffer } from '@kit.ArkTS';
  
  function generateRandom(len: number) {
    let rand = cryptoFramework.createRandom();
    let generateRandSync = rand.generateRandomSync(len);
    return generateRandSync;
  }
  
  function genIvParamsSpec() {
    let ivBlob = generateRandom(8);
    let ivParamsSpec: cryptoFramework.IvParamsSpec = {
      algName: 'IvParamsSpec',
      iv: ivBlob
    };
    return ivParamsSpec;
  }
  
  let iv = genIvParamsSpec();
  
  // Encrypt the message.
  function encryptMessage(symKey: cryptoFramework.SymKey, plainText: cryptoFramework.DataBlob) {
    let cipher = cryptoFramework.createCipher('RC2|CBC|PKCS7');
    cipher.initSync(cryptoFramework.CryptoMode.ENCRYPT_MODE, symKey, iv);
    let cipherData = cipher.doFinalSync(plainText);
    return cipherData;
  }
  
  // Decrypt the message.
  function decryptMessage(symKey: cryptoFramework.SymKey, cipherText: cryptoFramework.DataBlob) {
    let decoder = cryptoFramework.createCipher('RC2|CBC|PKCS7');
    decoder.initSync(cryptoFramework.CryptoMode.DECRYPT_MODE, symKey, iv);
    let decryptData = decoder.doFinalSync(cipherText);
    return decryptData;
  }
  
  function genSymKeyByData(symKeyData: Uint8Array) {
    let symKeyBlob: cryptoFramework.DataBlob = { data: symKeyData };
    let rc2Generator = cryptoFramework.createSymKeyGenerator('RC2');
    let symKey = rc2Generator.convertKeySync(symKeyBlob);
    console.info('convertKeySync result: success.');
    return symKey;
  }
  
  function rc2CBC() {
    try {
      let keyData = new Uint8Array([83, 217, 231, 76, 28, 113, 23, 219, 250, 71, 209, 210, 205, 97, 32, 159]);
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
    } catch (error) {
      console.error(`RC2 CBC failed: errCode: ${error.code}, message: ${error.message}`);
    }
  }
  ```

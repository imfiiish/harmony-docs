---
title: "How do I use the RSA public key (string) issued by the server to encrypt plaintext?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-crypto-architecture-3
fileName: faqs-crypto-architecture-3
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > System Development > Security > Cryptographical Operations (Crypto Architecture)"
updated: "2026-11-11 07:46:01"
---
# How do I use the RSA public key (string) issued by the server to encrypt plaintext?

Replace **pubKeyStr** with the RSA public key issued by the server.

Sample code:

```
import { buffer, util } from '@kit.ArkTS';
import { cryptoFramework } from '@kit.CryptoArchitectureKit';
/**
 * Encrypt using RSA asymmetric key (PKCS1 mode)
 * @param message Clear text data to be encrypted
 * @returns Encrypted string, encoded in base64 format
 */
export async function encryptRSA(message: string) {
  // Server issues RSA public key string (base64 encoding)
  let pubKeyStr = "MIGfMA0GCSqGSIb3DQEBAQUAA4GNADCBiQKBgQDFQArGDm5BXM4jHHuZGIb/kUoqrSjXkjqPLgrDmqBFxNyYsyxvyFRO10nStQwdRkQkh5lZ5sqC1G/z6lyDPpEySTBo9S5GLZ2Tj4yinNjcMXmOwiHfyQAQo9LwdlyTedwRchg0fYewWBVTVhGcWPowT1aA+GnQhYwNmaS/iKQsNQIDAQAB";
  // Initialize Base64 tool instance
  let base64Helper = new util.Base64Helper();
  // Convert the public key to Uint8Array and package it as a DataBlob type
  let pubKeyBlob: cryptoFramework.DataBlob = { data: base64Helper.decodeSync(pubKeyStr) };
  // Create RSA key generator
  let rsaGenerator = cryptoFramework.createAsyKeyGenerator('RSA1024');
  // Convert the public key wrapper data pubKeyBlob into a key pair type KeyPair
  let keyPair = await rsaGenerator.convertKey(pubKeyBlob, null);
  // Create a Cipher object
  let cipher = cryptoFramework.createCipher('RSA1024|PKCS1');
  // Initialize encryption mode and specify the key keyPair. pubKey
  await cipher.init(cryptoFramework.CryptoMode.ENCRYPT_MODE, keyPair.pubKey, null);
  // Packaging requires encrypted plaintext
  let plainTextBlob: cryptoFramework.DataBlob = { data: new Uint8Array(buffer.from(message, 'utf-8').buffer) };
  // Pass in plaintext and retrieve encrypted data
  let encryptBlob = await cipher.doFinal(plainTextBlob);
  // Return encrypted string
  return base64Helper.encodeToStringSync(encryptBlob.data);
}
```

**Reference**

[Encryption and Decryption with an RSA Asymmetric Key Pair (PKCS1)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/crypto-rsa-encoded-decoded)

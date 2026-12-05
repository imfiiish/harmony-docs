---
title: "How do I use an existing certificate to encrypt an RSA public key?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-crypto-architecture-23
fileName: faqs-crypto-architecture-23
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > System Development > Security > Cryptographical Operations (Crypto Architecture)"
updated: "2026-05-15 01:46:52"
---
# How do I use an existing certificate to encrypt an RSA public key?

**Symptom**

When **rsaPubKeyEncrypt()** is called with the public key in a PEM certificate, the initialization fails. The public key in the sample in the usage guide can be successfully encrypted. However, the encrypted data is displayed as garbled characters after being converted to a string.

**Solution**

You can convert the data to a string in the Base64 or hexadecimal format. For details, see the following code:

```
function uint8ArrayToHexStr(data: Uint8Array): string {
  let hexString = '';
  let i: number;
  for (i = 0; i < data.length; i++) {
    let char = ('00' + data[i].toString(16)).slice(-2);
    hexString += char;
  }
  return hexString;
}
```

Use the correct certificate data for processing.

```
import { cryptoFramework } from '@kit.CryptoArchitectureKit';

async function rsaPubKeyEncrypt(pubKey: cryptoFramework.PubKey, plainText: cryptoFramework.DataBlob) {
  try {
    let asyKeyGenerator = cryptoFramework.createAsyKeyGenerator('RSA1024');
    let keyGenPromise: cryptoFramework.KeyPair =
      await asyKeyGenerator.convertKey({ data: pubKey.getEncoded().data }, null);
    let cipher = cryptoFramework.createCipher('RSA1024|PKCS1');
    await cipher.init(cryptoFramework.CryptoMode.ENCRYPT_MODE, keyGenPromise.pubKey, null);
    let encryptData = await cipher.doFinal(plainText);
    return uint8ArrayToHexStr(encryptData.data);
  } catch (err) {
    console.info(err);
    return uint8ArrayToHexStr(new Uint8Array());
  }
}
```

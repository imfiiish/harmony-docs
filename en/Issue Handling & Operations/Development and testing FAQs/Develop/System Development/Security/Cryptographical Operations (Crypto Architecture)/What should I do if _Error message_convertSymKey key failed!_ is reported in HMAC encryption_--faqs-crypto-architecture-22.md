---
title: "What should I do if 'Error message:convertSymKey key failed!' is reported in HMAC encryption?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-crypto-architecture-22
fileName: faqs-crypto-architecture-22
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > System Development > Security > Cryptographical Operations (Crypto Architecture)"
updated: "2026-11-20 03:44:06"
---
# What should I do if "Error message:convertSymKey key failed!" is reported in HMAC encryption?

**Symptom**

The error message "Error message:convertSymKey key failed!" is displayed during HMAC encryption.

**Solution**

Check whether the key length (in Bits) of the digest algorithm (for example, SHA224) corresponding to the HMAC algorithm is the same as that in the code. If the key lengths are different, the error message "convertSymKey key failed!" may be displayed.

The following uses the HMAC algorithm as the message authentication code algorithm and SHA224 as the digest algorithm as an example. When the key length is 28 bytes, the code runs successfully. When the key length is 26 bytes, the error message "convertSymKey key failed!" is displayed.

```
import { cryptoFramework } from '@kit.CryptoArchitectureKit';
import { buffer } from '@kit.ArkTS';

@Entry
@Component
struct HMACFailed {
  // ...
  ConvertKeySync() {
    // The symmetric key length is 28 bytes, 224 bits
    let keyMessage = '87654321abcdefgh87654321abcd'; // Execution successful
    // Execution successful. key encoded data:56,55,54,53,52,51,50,49,97,98,99,100,101,102,103,104,56,55,54,53,52,51,50,49,97,98,99,100
    // The symmetric key length is 26 bytes, 208 bits
    // let keyMessage = '87654321abcdefgh87654321ab'; // Execution failed
    // Execution failed,error message: convertSymKey key failed! 
    let keyBlob: cryptoFramework.DataBlob = {
      data: new Uint8Array(buffer.from(keyMessage, 'utf-8').buffer)
    }
    // Message Authentication Code Algorithm: HMAC, Digest Algorithm: SHA224, Key Length (bits): 224, String Parameter: HMAC|SHA224 
    let symKeyGenerator = cryptoFramework.createSymKeyGenerator('HMAC|SHA224');
    let key = symKeyGenerator.convertKeySync(keyBlob);
    let encodedKey = key.getEncoded();
    console.info('key encoded data:' + encodedKey.data);
  }
  // ...
}
```

**Reference**

[HMAC](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/crypto-key-generation-conversion#hmac)

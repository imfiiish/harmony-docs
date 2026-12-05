---
title: "Converting a Compressed or Uncompressed ECC Public Key (ArkTS)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/crypto-convert-compressed-or-uncompressed-ecc-pubkey
fileName: crypto-convert-compressed-or-uncompressed-ecc-pubkey
lang: en
section: "Guides and API references > Guides > System > Security > Crypto Architecture Kit > Key Generation and Conversion"
updated: "2026-12-02 11:53:21"
---
# Converting a Compressed or Uncompressed ECC Public Key (ArkTS)

You can generate a public key object (**PubKey**) from ECC public key data or obtain the ECC public key data from a public key (**PubKey**) object.

Currently, only ECC public key data in compressed or uncompressed format that complies with the X.509 standard is supported. The public key data here must be a complete X.509 public key. If you only have point data, see [ECC Compressed/Uncompressed Point Format Conversion](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/crypto-convert-compressed-or-uncompressed-ecc-point).

For details about the ECC algorithm specifications, see [Asymmetric Key Generation and Conversion Specifications: ECC](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/crypto-key-generation-conversion#ecc).

You can specify the string parameter **format** to set the format of the ECC public key data to obtain. To obtain compressed data that complies with the X.509 standard, set **format** to **"X509|COMPRESSED"**. To obtain uncompressed data, set **format** to **"X509|UNCOMPRESSED"**.

#### Converting Uncompressed Public Key Data to Compressed Public Key Data

1. Encapsulate uncompressed ECC public key data of the Uint8Array type into a [DataBlob](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-cryptoframework#datablob) object.
  You can pass either the public key or the private key. In the following example, an uncompressed public key is passed.
2. Call [cryptoFramework.createAsyKeyGenerator](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-cryptoframework#cryptoframeworkcreateasykeygenerator) with the string parameter **'ECC_BrainPoolP256r1'** to create an asymmetric key generator (**AsyKeyGenerator**) object for a 256-bit ECC key pair.
3. Call [AsyKeyGenerator.convertKey](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-cryptoframework#convertkey-3) to convert the **DataBlob** object into an asymmetric key (**KeyPair**) object.
4. Call [PubKey.getEncodedDer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-cryptoframework#getencodedder12) with **format** set to **'X509|COMPRESSED'** to obtain the byte stream of the compressed public key.

```
import { cryptoFramework } from '@kit.CryptoArchitectureKit';
import { BusinessError } from '@kit.BasicServicesKit';

async function eccPubUncompressedToCompressed() {
  try {
    let pkData =
      new Uint8Array([48, 90, 48, 20, 6, 7, 42, 134, 72, 206, 61, 2, 1, 6, 9, 43, 36, 3, 3, 2, 8, 1, 1, 7, 3, 66, 0, 4,
        143, 39, 57, 249, 145, 50, 63, 222, 35, 70, 178, 121, 202, 154, 21, 146, 129, 75, 76, 63, 8, 195, 157, 111, 40,
        217, 215, 148, 120, 224, 205, 82, 83, 92, 185, 21, 211, 184, 5, 19, 114, 33, 86, 85, 228, 123, 242, 206, 200,
        98, 178, 184, 130, 35, 232, 45, 5, 202, 189, 11, 46, 163, 156, 152]);
    let pubKeyBlob: cryptoFramework.DataBlob = { data: pkData };
    let generator = cryptoFramework.createAsyKeyGenerator('ECC_BrainPoolP256r1');
    let keyPair = await generator.convertKey(pubKeyBlob, null);
    let returnBlob = keyPair.pubKey.getEncodedDer('X509|COMPRESSED');
    console.info('returnBlob data: ' + returnBlob.data);
  } catch (err) {
    let e: BusinessError = err as BusinessError;
    console.error(`eccPubUncompressedToCompressed failed: errCode: ${e.code}, errMsg: ${e.message}`);
  }
}
```

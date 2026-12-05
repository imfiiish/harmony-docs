---
title: "Randomly Generating an Asymmetric Key Pair (ArkTS)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/crypto-generate-asym-key-pair-randomly
fileName: crypto-generate-asym-key-pair-randomly
lang: en
section: "Guides and API references > Guides > System > Security > Crypto Architecture Kit > Key Generation and Conversion"
updated: "2026-12-02 11:53:17"
---
# Randomly Generating an Asymmetric Key Pair (ArkTS)

This topic uses RSA and SM2 as an example to describe how to generate an asymmetric key pair (**KeyPair**) and obtain the binary data.

The asymmetric key pair may be used for subsequent operations such as encryption and decryption, and binary data may be used for storage or transmission.

#### Randomly Generating an RSA Key Pair

For details about the algorithm specifications, see [Asymmetric Key Generation and Conversion Specifications: RSA](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/crypto-key-generation-conversion#rsa).

1. Call [cryptoFramework.createAsyKeyGenerator](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-cryptoframework#cryptoframeworkcreateasykeygenerator) with the string parameter **'RSA1024|PRIMES_2'** to create an asymmetric key generator (**AsyKeyGenerator**) object for a 1024-bit RSA key with two primes.
2. Call [AsyKeyGenerator.generateKeyPair](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-cryptoframework#generatekeypair-1) to randomly generate an asymmetric key pair (**KeyPair**).
  The **KeyPair** object includes a public key (**PubKey**) and a private key (**PriKey**).
3. Call [PubKey.getEncoded](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-cryptoframework#getencoded) to obtain the binary data of the public key, and call [PriKey.getEncoded](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-cryptoframework#getencoded) to obtain the binary data of the private key.

- Example: Randomly generate an RSA key pair (using promise-based APIs).
  ```
  import { cryptoFramework } from '@kit.CryptoArchitectureKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  
  function generateAsyKey() {
    // Create an AsyKeyGenerator instance.
    let rsaGenerator = cryptoFramework.createAsyKeyGenerator('RSA1024|PRIMES_2');
    // Use AsyKeyGenerator to randomly generate an asymmetric key pair.
    let keyGenPromise = rsaGenerator.generateKeyPair();
    keyGenPromise.then(keyPair => {
      let pubKey = keyPair.pubKey;
      let priKey = keyPair.priKey;
      // Obtain the binary data of the asymmetric key pair.
      let pkBlob = pubKey.getEncoded();
      let skBlob = priKey.getEncoded();
      console.info('pk bin data: ' + pkBlob.data);
      console.info('sk bin data: ' + skBlob.data);
    }).catch((error: BusinessError) => {
      console.error(`generateAsyKey failed: errCode: ${error.code}, message: ${error.message}`);
    });
  }
  ```
- Example: Randomly generate an RSA key pair (using the synchronous API [generateKeyPairSync](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-cryptoframework#generatekeypairsync12)).
  ```
  import { cryptoFramework } from '@kit.CryptoArchitectureKit';
  
  function generateAsyKeySync() {
    // Create an AsyKeyGenerator instance.
    let rsaGenerator = cryptoFramework.createAsyKeyGenerator('RSA1024|PRIMES_2');
    // Use AsyKeyGenerator to randomly generate an asymmetric key pair.
    try {
      let keyPair = rsaGenerator.generateKeyPairSync();
      if (keyPair != null) {
        let pubKey = keyPair.pubKey;
        let priKey = keyPair.priKey;
        // Obtain the binary data of the asymmetric key pair.
        let pkBlob = pubKey.getEncoded();
        let skBlob = priKey.getEncoded();
        console.info('pk bin data: ' + pkBlob.data);
        console.info('sk bin data: ' + skBlob.data);
      } else {
        console.error('[Sync]: get key pair result: fail!');
      }
    } catch (e) {
      console.error(`get key pair failed: errCode: ${e.code}, message: ${e.message}`);
    }
  }
  ```

#### Randomly Generating an SM2 Key Pair

For details about the algorithm specifications, see [Asymmetric Key Generation and Conversion Specifications: SM2](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/crypto-key-generation-conversion#sm2).

1. Call [cryptoFramework.createAsyKeyGenerator](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-cryptoframework#cryptoframeworkcreateasykeygenerator) with the string parameter **'SM2_256'** to create an asymmetric key generator (**AsyKeyGenerator**) object for a 256-bit SM2 key pair.
2. Call [AsyKeyGenerator.generateKeyPair](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-cryptoframework#generatekeypair-1) to randomly generate an asymmetric key pair (**KeyPair**).
  The **KeyPair** object includes a public key (**PubKey**) and a private key (**PriKey**).
3. Call [PubKey.getEncoded](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-cryptoframework#getencoded) to obtain the binary data of the public key, and call [PriKey.getEncoded](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-cryptoframework#getencoded) to obtain the binary data of the private key.

- Example: Randomly generate an SM2 key pair (using promise-based APIs).
  ```
  import { cryptoFramework } from '@kit.CryptoArchitectureKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  
  function generateSM2Key() {
    // Create an AsyKeyGenerator instance.
    let sm2Generator = cryptoFramework.createAsyKeyGenerator('SM2_256');
    // Use AsyKeyGenerator to randomly generate an asymmetric key pair.
    let keyGenPromise = sm2Generator.generateKeyPair();
    keyGenPromise.then(keyPair => {
      let pubKey = keyPair.pubKey;
      let priKey = keyPair.priKey;
      // Obtain the binary data of the asymmetric key pair.
      let pkBlob = pubKey.getEncoded();
      let skBlob = priKey.getEncoded();
      console.info('pk bin data: ' + pkBlob.data);
      console.info('sk bin data: ' + skBlob.data);
    }).catch((error: BusinessError) => {
      console.error(`generateSM2Key failed: errCode: ${error.code}, message: ${error.message}`);
    });
  }
  ```
- Example: Randomly generate an RSA key pair (using the synchronous API [generateKeyPairSync](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-cryptoframework#generatekeypairsync12)).
  ```
  import { cryptoFramework } from '@kit.CryptoArchitectureKit';
  
  function generateSM2KeySync() {
    // Create an AsyKeyGenerator instance.
    let sm2Generator = cryptoFramework.createAsyKeyGenerator('SM2_256');
    // Use AsyKeyGenerator to randomly generate an asymmetric key pair.
    try {
      let keyPair = sm2Generator.generateKeyPairSync();
      if (keyPair != null) {
        let pubKey = keyPair.pubKey;
        let priKey = keyPair.priKey;
        // Obtain the binary data of the asymmetric key pair.
        let pkBlob = pubKey.getEncoded();
        let skBlob = priKey.getEncoded();
        console.info('pk bin data: ' + pkBlob.data);
        console.info('sk bin data: ' + skBlob.data);
      } else {
        console.error('[Sync]: get key pair result: fail!');
      }
    } catch (e) {
      console.error(`get key pair failed: errCode: ${e.code}, message: ${e.message}`);
    }
  }
  ```

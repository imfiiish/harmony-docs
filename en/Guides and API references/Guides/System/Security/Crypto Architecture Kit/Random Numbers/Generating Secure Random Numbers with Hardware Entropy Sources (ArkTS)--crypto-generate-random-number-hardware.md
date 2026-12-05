---
title: "Generating Secure Random Numbers with Hardware Entropy Sources (ArkTS)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/crypto-generate-random-number-hardware
fileName: crypto-generate-random-number-hardware
lang: en
section: "Guides and API references > Guides > System > Security > Crypto Architecture Kit > Random Numbers"
updated: "2026-12-02 11:53:11"
---
# Generating Secure Random Numbers with Hardware Entropy Sources (ArkTS)

Starting from API version 21, a hardware entropy source can be used to generate secure random numbers.

Random numbers are used to generate temporary session keys and asymmetric encryption algorithm keys. In encryption and decryption, a secure random number generator must feature randomness, unrepeatability, and unpredictability.

A stronger entropy source makes random numbers harder to predict or replicate, achieving true randomness.

You need to call the [HUKS](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/huks-overview) APIs to implement the hardware entropy source.

You can call APIs to:

- Generate a secure random number of the specified length and use it to generate a key.
- Enable the hardware entropy source.
- Generate a series of random sequences based on a seed.

It will be helpful if you have basic knowledge of encryption and decryption and understand the following basic concepts:

- **Internal state**
  A value in the random number generator memory. The same internal state produces a random number of the same sequence.
- **Random seed**
  A number used to initialize the internal state of a pseudorandom number generator. The random number generator generates a series of random sequences based on the seeds.
  In the OpenSSL implementation, the internal state of the random number generator changes continuously. Therefore, the generated random number sequences are different even if the same seed is used.

#### Supported Algorithms and Specifications

After the hardware entropy source is set, use the **RAND_priv_bytes** API of OpenSSL to generate secure random numbers.

| Algorithm | Length (Byte) |
| --- | --- |
| CTR_DRBG | [1, INT_MAX] |

#### How to Develop

1. Call [cryptoFramework.createRandom](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-cryptoframework#cryptoframeworkcreaterandom) to create a **Random** instance.
2. Call [cryptoFramework.enableHardwareEntropy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-cryptoframework#enablehardwareentropy21) to enable the hardware entropy source.
3. (Optional) Call [Random.setSeed](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-cryptoframework#setseed) to set a seed for the random number generator.
4. Call [Random.generateRandom](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-cryptoframework#generaterandom) or [Random.generateRandomSync](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-cryptoframework#generaterandomsync10) to generate a secure random number.
  The length of the random number to generate ranges from **1** to **INT_MAX**, in bytes.

- Return the result using **await**:
  ```
  import { cryptoFramework } from '@kit.CryptoArchitectureKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  
  async function doRand() {
    try {
      let rand = cryptoFramework.createRandom();
      rand.enableHardwareEntropy();
      let seed = new Uint8Array([1, 2, 3]);
      rand.setSeed({ data: seed });
      let len = 12;
      let randOutput = await rand.generateRandom(len);
      console.info('rand output: ' + randOutput.data);
    } catch (err) {
      let e: BusinessError = err as BusinessError;
      console.error(`call failed: errCode: ${e.code}, errMsg: ${e.message}`);
    }
  }
  ```
- Return the result synchronously:
  ```
  import { cryptoFramework } from '@kit.CryptoArchitectureKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  
  function doRandBySync() {
    let rand = cryptoFramework.createRandom();
    rand.enableHardwareEntropy();
    let len = 24; // Generate a 24-byte random number.
    try {
      let randData = rand.generateRandomSync(len);
      if (randData.data.length !== 0) {
        console.info('[Sync]: rand result: ' + randData.data);
      } else {
        console.error('[Sync]: get rand result: fail!');
      }
    } catch (error) {
      let e: BusinessError = error as BusinessError;
      console.error(`do rand failed: errCode: ${e.code}, message: ${e.message}`);
    }
  }
  ```

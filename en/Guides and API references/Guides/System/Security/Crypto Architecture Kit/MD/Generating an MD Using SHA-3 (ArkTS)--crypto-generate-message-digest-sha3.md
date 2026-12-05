---
title: "Generating an MD Using SHA-3 (ArkTS)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/crypto-generate-message-digest-sha3
fileName: crypto-generate-message-digest-sha3
lang: en
section: "Guides and API references > Guides > System > Security > Crypto Architecture Kit > MD"
updated: "2026-12-02 11:53:17"
---
# Generating an MD Using SHA-3 (ArkTS)

Starting from API version 22, the algorithm library supports digest computation using this algorithm.

For details about the algorithm specifications, see [Supported Algorithms and Specifications](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/crypto-generate-message-digest-overview#supported-algorithms-and-specifications).

#### How to Develop

During the MD operation, you can [pass in all the data at a time](#generating-an-md-by-passing-in-full-data) or [pass in data by segment](#generating-an-md-by-passing-in-data-by-segment). For the same piece of data, the result will be the same no matter how the data is passed. Use the appropriate method based on the data size.

The following provides examples with different data passing methods.

#### Generating an MD by Passing In Full Data

1. Call [cryptoFramework.createMd](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-cryptoframework#cryptoframeworkcreatemd) with the MD algorithm **SHA3-256** to create a message digest (**Md**) instance.
2. Call [Md.update](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-cryptoframework#update-6) to pass in the full data. The amount of data to be passed in by a single **Mac.update()** call is not limited.
3. Call [Md.digest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-cryptoframework#digest) to generate an MD.
4. Call [Md.getMdLength](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-cryptoframework#getmdlength) to obtain the MD length, in bytes.

- Example: Pass in the full data to generate an MD using **await**.
  ```
  import { cryptoFramework } from '@kit.CryptoArchitectureKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  import { buffer } from '@kit.ArkTS';
  
  async function doMd() {
    try {
      let mdAlgName = 'SHA3-256'; // Digest algorithm name.
      let message = 'mdTestMessage'; // Data to be digested.
      let md = cryptoFramework.createMd(mdAlgName);
      // When the amount of data is small, you can call update only once to pass in all the data. The API does not limit the input length.
      await md.update({ data: new Uint8Array(buffer.from(message, 'utf-8').buffer) });
      let mdResult = await md.digest();
      console.info('Md result: ' + mdResult.data);
      let mdLen = md.getMdLength();
      console.info('md len: ' + mdLen);
    } catch (err) {
      let e: BusinessError = err as BusinessError;
      console.error(`call failed: errCode: ${e.code}, errMsg: ${e.message}`);
    }
  }
  ```
- Example: Pass in the full data to generate an MD using a synchronous API.
  ```
  import { cryptoFramework } from '@kit.CryptoArchitectureKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  import { buffer } from '@kit.ArkTS';
  
  function doMdBySync() {
    try {
      let mdAlgName = 'SHA3-256'; // Digest algorithm name.
      let message = 'mdTestMessage'; // Data to be digested.
      let md = cryptoFramework.createMd(mdAlgName);
      // When the amount of data is small, you can call update only once to pass in all the data. The API does not limit the input length.
      md.updateSync({ data: new Uint8Array(buffer.from(message, 'utf-8').buffer) });
      let mdResult = md.digestSync();
      console.info('[Sync]:Md result: ' + mdResult.data);
      let mdLen = md.getMdLength();
      console.info('md len: ' + mdLen);
    } catch (err) {
      let e: BusinessError = err as BusinessError;
      console.error(`call failed: errCode: ${e.code}, errMsg: ${e.message}`);
    }
  }
  ```

#### Generating an MD by Passing In Data by Segment

1. Call [cryptoFramework.createMd](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-cryptoframework#cryptoframeworkcreatemd) with the MD algorithm **SHA3-256** to create a message digest (**Md**) instance.
2. Call [Md.update](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-cryptoframework#update-7) multiple times to pass in 20 bytes each time.
3. Call [Md.digest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-cryptoframework#digest-1) to generate an MD.
4. Call [Md.getMdLength](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-cryptoframework#getmdlength) to obtain the MD length, in bytes.

- Example: Pass in data by segment to generate an MD using **await**.
  ```
  import { cryptoFramework } from '@kit.CryptoArchitectureKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  import { buffer } from '@kit.ArkTS';
  
  async function doLoopMd() {
    try {
      let mdAlgName = 'SHA3-256'; // Digest algorithm name.
      let md = cryptoFramework.createMd(mdAlgName);
      // Assume the message is 43 bytes in total, and after UTF-8 decoding, it is also 43 bytes.
      let messageText = 'aaaaa.....bbbbb.....ccccc.....ddddd.....eee';
      let messageData = new Uint8Array(buffer.from(messageText, 'utf-8').buffer);
      let updateLength = 20; // Assume update is performed in segments of 20 bytes; there is actually no such requirement.
      for (let i = 0; i < messageData.length; i += updateLength) {
        let updateMessage = messageData.subarray(i, i + updateLength);
        let updateMessageBlob: cryptoFramework.DataBlob = { data: updateMessage };
        await md.update(updateMessageBlob);
      }
      let mdOutput = await md.digest();
      console.info('md result: ' + mdOutput.data);
      let mdLen = md.getMdLength();
      console.info('md len: ' + mdLen);
    } catch (err) {
      let e: BusinessError = err as BusinessError;
      console.error(`call failed: errCode: ${e.code}, errMsg: ${e.message}`);
    }
  }
  ```
- Example: Pass in data by segment to generate an MD using a synchronous API.
  ```
  import { cryptoFramework } from '@kit.CryptoArchitectureKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  import { buffer } from '@kit.ArkTS';
  
  function doLoopMdBySync() {
    try {
      let mdAlgName = 'SHA3-256'; // Digest algorithm name.
      let md = cryptoFramework.createMd(mdAlgName);
      // Assume the message is 43 bytes in total, and it is also 43 bytes after UTF-8 decoding.
      let messageText = 'aaaaa.....bbbbb.....ccccc.....ddddd.....eee';
      let messageData = new Uint8Array(buffer.from(messageText, 'utf-8').buffer);
      let updateLength = 20; // Assume update is performed in 20-byte segments, though there is no actual requirement.
      for (let i = 0; i < messageData.length; i += updateLength) {
        let updateMessage = messageData.subarray(i, i + updateLength);
        let updateMessageBlob: cryptoFramework.DataBlob = { data: updateMessage };
        md.updateSync(updateMessageBlob);
      }
      let mdOutput = md.digestSync();
      console.info('[Sync]:md result: ' + mdOutput.data);
      let mdLen = md.getMdLength();
      console.info('md len: ' + mdLen);
    } catch (err) {
      let e: BusinessError = err as BusinessError;
      console.error(`call failed: errCode: ${e.code}, errMsg: ${e.message}`);
    }
  }
  ```

---
title: "HMAC (ArkTS)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/huks-hmac-arkts
fileName: huks-hmac-arkts
lang: en
section: "Guides and API references > Guides > System > Security > Universal Keystore Kit > Local Key Management > Key Use > HMAC"
updated: "2026-12-02 11:53:32"
---
# HMAC (ArkTS)

Hash-based Message Authentication Code (HMAC) is a specific type of message authentication code (MAC) involving a cryptographic hash function and a secret cryptographic key. For details about the scenarios and supported algorithm specifications, see [HMAC Overview and Algorithm Specifications](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/huks-hmac-overview).

#### How to Develop

**Key Generation**

1. Specify the key alias. For details about the naming rules, see [Key Generation Overview and Algorithm Specifications](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/huks-key-generation-overview).
2. Initialize the key property set.
3. Use [generateKeyItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-huks#huksgeneratekeyitem9) to generate a key. For details about the HMAC specifications supported, see [Supported Algorithms](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/huks-key-generation-overview#supported-algorithms).

You can also import a key. For details about the supported algorithms, see [Supported Algorithms](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/huks-key-import-overview#supported-algorithms).

**HMAC Generation**

1. Obtain the key alias.
2. Obtain the data to be calculated.
3. Use [initSession](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-huks#huksinitsession9) to initialize a key session. The session handle is returned after the initialization.
4. Use [finishSession](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-huks#huksfinishsession9) to finish the session and obtain the hashed data.

```
/*
 * Perform HMAC calculation using promise-based APIs.
 */
import { huks } from '@kit.UniversalKeystoreKit';

let hmacKeyAlias = 'test_HMAC';
let handle: number;
let plainText = '123456';
let hashData: Uint8Array;

function stringToUint8Array(str: String) {
  let arr: number[] = [];
  for (let i = 0, j = str.length; i < j; ++i) {
    arr.push(str.charCodeAt(i));
  }
  return new Uint8Array(arr);
}

function uint8ArrayToString(fileData: Uint8Array) {
  let dataString = '';
  for (let i = 0; i < fileData.length; i++) {
    dataString += String.fromCharCode(fileData[i]);
  }
  return dataString;
}

function getHMACProperties() {
  const properties: huks.HuksParam[] = [{
    tag: huks.HuksTag.HUKS_TAG_ALGORITHM,
    value: huks.HuksKeyAlg.HUKS_ALG_HMAC
  }, {
    tag: huks.HuksTag.HUKS_TAG_KEY_SIZE,
    value: huks.HuksKeySize.HUKS_AES_KEY_SIZE_256
  }, {
    tag: huks.HuksTag.HUKS_TAG_PURPOSE,
    value: huks.HuksKeyPurpose.HUKS_KEY_PURPOSE_MAC
  }, {
    tag: huks.HuksTag.HUKS_TAG_DIGEST,
    value: huks.HuksKeyDigest.HUKS_DIGEST_SHA384,
  }];
  return properties;
}

/* 1. Generate an HMAC key. */
async function generateHMACKey() {
  let options: huks.HuksOptions = {
    properties: getHMACProperties()
  };

  try {
    await huks.generateKeyItem(hmacKeyAlias, options);
    console.info(`promise: generate HMAC Key success`);
  } catch (error) {
    console.error(`promise: generate HMAC Key failed, ${JSON.stringify(error)}`);
    throw error as Error;
  }
}
/* 2. Perform HMAC calculation. */
async function hMACData() {
  let options: huks.HuksOptions = {
    properties: getHMACProperties(),
    inData: stringToUint8Array(plainText)
  }

  try {
    const data = await huks.initSession(hmacKeyAlias, options);
    handle = data.handle;
  } catch (error) {
    console.error(`promise: init session failed, ${JSON.stringify(error)}`);
    throw error as Error;
  }

  try {
    const data = await huks.finishSession(handle, options);
    console.info(`promise: HMAC data success, data is ` + uint8ArrayToString(data.outData as Uint8Array));
    hashData = data.outData as Uint8Array;
  } catch (error) {
    console.error(`promise: HMAC data failed, ${JSON.stringify(error)}`);
    throw error as Error;
  }
}

async function executeHMAC() {
  await generateHMACKey();
  await hMACData();
}
```

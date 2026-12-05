---
title: "CMAC (ArkTS)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/huks-cmac-arkts
fileName: huks-cmac-arkts
lang: en
section: "Guides and API references > Guides > System > Security > Universal Keystore Kit > Local Key Management > Key Use > CMAC"
updated: "2026-12-02 11:53:31"
---
# CMAC (ArkTS)

Cipher-based Message Authentication Code (CMAC) is a type of message authentication code (MAC) based on block ciphers. Currently, it supports 3DES.

This feature is only supported on wearables.

#### How to Develop

**Key Generation**

1. Obtain the parameters for key generation.
2. Call [generateKeyItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-huks#huksgeneratekeyitem9) to generate a key. The supported key length is 128 bits.

In addition, you can import an existing key by referring to [Supported Algorithms](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/huks-key-import-overview#supported-algorithms).

**CMAC Execution**

1. Obtain CMAC algorithm parameter settings.
2. Call [initSession](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-huks#huksinitsession9) to initialize a key session and obtain the session handle.
3. Call [finishSession](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-huks#huksfinishsession9) to end the key session and obtain the MAC data.

```
/*
 * Perform CMAC operation using promise-based APIs.
 */
import { huks } from '@kit.UniversalKeystoreKit';
import { BusinessError } from "@kit.BasicServicesKit";
import { cryptoFramework } from '@kit.CryptoArchitectureKit';

let keyAlias = 'test_cmac';
let handle: number;
let plainText = '123456';
let IV = cryptoFramework.createRandom().generateRandomSync(8).data;
let macData: Uint8Array;

function StringToUint8Array(str: String) {
  let arr: number[] = new Array();
  for (let i = 0, j = str.length; i < j; ++i) {
    arr.push(str.charCodeAt(i));
  }
  return new Uint8Array(arr);
}

function Uint8ArrayToString(fileData: Uint8Array) {
  let dataString = '';
  for (let i = 0; i < fileData.length; i++) {
    dataString += String.fromCharCode(fileData[i]);
  }
  return dataString;
}

function GenerateKeyProperties() {
  const properties: Array<huks.HuksParam> = [{
    tag: huks.HuksTag.HUKS_TAG_ALGORITHM,
    value: huks.HuksKeyAlg.HUKS_ALG_3DES
  }, {
    tag: huks.HuksTag.HUKS_TAG_KEY_SIZE,
    value: huks.HuksKeySize.HUKS_3DES_KEY_SIZE_128
  }, {
    tag: huks.HuksTag.HUKS_TAG_PURPOSE,
    value: huks.HuksKeyPurpose.HUKS_KEY_PURPOSE_MAC
  }];
  return properties;
}

function GetCmacProperties() {
  const properties: Array<huks.HuksParam> = [{
    tag: huks.HuksTag.HUKS_TAG_ALGORITHM,
    value: huks.HuksKeyAlg.HUKS_ALG_CMAC
  }, {
    tag: huks.HuksTag.HUKS_TAG_KEY_SIZE,
    value: huks.HuksKeySize.HUKS_3DES_KEY_SIZE_128
  }, {
    tag: huks.HuksTag.HUKS_TAG_PURPOSE,
    value: huks.HuksKeyPurpose.HUKS_KEY_PURPOSE_MAC
  }, {
    tag: huks.HuksTag.HUKS_TAG_BLOCK_MODE,
    value: huks.HuksCipherMode.HUKS_MODE_CBC
  }, {
    tag: huks.HuksTag.HUKS_TAG_PADDING,
    value: huks.HuksKeyPadding.HUKS_PADDING_ISO_IEC_9797_1
  }, {
    tag: huks.HuksTag.HUKS_TAG_IV,
    value: IV
  }];
  return properties;
}

async function GenerateCmacKey() {
  /*
   * 1.1. Obtain the parameters for key generation.
   */
  let genProperties = GenerateKeyProperties();
  let options: huks.HuksOptions = {
    properties: genProperties
  }
  /*
   * 1.2. Call generateKeyItem to generate a key.
   */
  await huks.generateKeyItem(keyAlias, options)
    .then(() => {
      console.info(`promise: generate cmac key success`);
    }).catch((error: BusinessError) => {
      console.error(`promise: generate cmac key failed, errCode : ${error.code}, errMsg : ${error.message}`);
    })
}

async function CmacData() {
  /*
   * 2.1 Obtain CMAC algorithm parameter settings.
   */
  let cmacProperties = GetCmacProperties();
  let options: huks.HuksOptions = {
    properties: cmacProperties,
    inData: StringToUint8Array(plainText)
  }
  /*
   * 2.2 Call initSession to obtain a session handle.
   */
  await huks.initSession(keyAlias, options)
    .then((data) => {
      handle = data.handle;
    }).catch((error: BusinessError) => {
      console.error(`promise: init EncryptData failed, errCode : ${error.code}, errMsg : ${error.message}`);
    })
  /*
   * 2.3 Call finishSession to obtain the CMAC result.
   */
  await huks.finishSession(handle, options)
    .then((data) => {
      macData = data.outData as Uint8Array;
      console.info(`promise: cmac data success, data is ${Uint8ArrayToString(macData)}`);
    }).catch((error: BusinessError) => {
      console.error(`promise: cmac data failed, errCode : ${error.code}, errMsg : ${error.message}`);
    })
}

async function testCMAC() {
  await GenerateCmacKey();
  await CmacData();
}
```

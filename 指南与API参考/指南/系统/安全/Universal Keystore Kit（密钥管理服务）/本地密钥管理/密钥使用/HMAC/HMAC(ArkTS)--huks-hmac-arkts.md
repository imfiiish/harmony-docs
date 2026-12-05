---
title: "HMAC(ArkTS)"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/huks-hmac-arkts
fileName: huks-hmac-arkts
lang: cn
section: "指南与API参考 > 指南 > 系统 > 安全 > Universal Keystore Kit（密钥管理服务） > 本地密钥管理 > 密钥使用 > HMAC"
updated: "2026-11-30 07:15:14"
---
# HMAC(ArkTS)

HMAC是密钥相关的哈希运算消息认证码（Hash-based Message Authentication Code）。具体的场景介绍及支持的算法规格，请参考[HMAC介绍及算法规格](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/huks-hmac-overview)。

#### 开发步骤

**生成密钥**

1. 指定密钥别名，密钥别名命名规范参考[密钥生成介绍及算法规格](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/huks-key-generation-overview)。
2. 初始化密钥属性集。
3. 调用[generateKeyItem](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-huks#huksgeneratekeyitem9)生成密钥，HMAC支持的规格请参考[密钥生成支持的算法](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/huks-key-generation-overview#支持的算法)。

除此之外，开发者也可以参考[密钥导入](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/huks-key-import-overview#支持的算法)的规格介绍，导入已有的密钥。

**执行HMAC**

1. 获取密钥别名。
2. 获取待运算的数据。
3. 调用[initSession](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-huks#huksinitsession9)初始化密钥会话，并获取会话的句柄handle。
4. 调用[finishSession](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-huks#huksfinishsession9)结束密钥会话，获取哈希后的数据。

```
/*
 * 以下以HMAC密钥的Promise操作使用为例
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

/* 1.生成 HMAC 密钥 */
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
/* 2.执行 HMAC 计算 */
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

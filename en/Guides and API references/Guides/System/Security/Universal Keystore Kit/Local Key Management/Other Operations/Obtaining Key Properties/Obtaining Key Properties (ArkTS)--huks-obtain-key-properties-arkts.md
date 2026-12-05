---
title: "Obtaining Key Properties (ArkTS)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/huks-obtain-key-properties-arkts
fileName: huks-obtain-key-properties-arkts
lang: en
section: "Guides and API references > Guides > System > Security > Universal Keystore Kit > Local Key Management > Other Operations > Obtaining Key Properties"
updated: "2026-12-02 11:53:31"
---
# Obtaining Key Properties (ArkTS)

This topic describes how to obtain properties of a key. Before the operation, ensure that the key exists in HUKS.

Lite wearables do not allow for obtaining key properties.

The [Group Key](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/huks-group-key-overview) feature is supported since API version 23.

#### How to Develop

1. Set the key alias (**keyAlias**), which cannot exceed 128 bytes.
2. Use [getKeyItemProperties](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-huks#huksgetkeyitemproperties9) to obtain the properties of the key based on **keyAlias** and **options**. **options** is a reserved parameter and is left empty currently.
3. You can find the key properties in the **properties** field in the [HuksReturnResult](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-huks#huksreturnresult9) object.

```
import { huks } from '@kit.UniversalKeystoreKit';

/* 1. Set the key alias. */
let keyAlias = 'keyAlias';
/* Leave options empty. */
let emptyOptions: huks.HuksOptions = {
  properties: []
};
let properties1: huks.HuksParam[] = [
  {
    tag: huks.HuksTag.HUKS_TAG_ALGORITHM,
    value: huks.HuksKeyAlg.HUKS_ALG_DH
  },
  {
    tag: huks.HuksTag.HUKS_TAG_PURPOSE,
    value: huks.HuksKeyPurpose.HUKS_KEY_PURPOSE_AGREE
  },
  {
    tag: huks.HuksTag.HUKS_TAG_KEY_SIZE,
    value: huks.HuksKeySize.HUKS_DH_KEY_SIZE_2048
  }
];

let huksOptions: huks.HuksOptions = {
  properties: properties1,
  inData: new Uint8Array([])
}

/* 3. Generate a key. */
function generateKeyItem(keyAlias: string, huksOptions: huks.HuksOptions) {
  return new Promise<void>((resolve, reject) => {
    try {
      huks.generateKeyItem(keyAlias, huksOptions, (error) => {
        if (error) {
          reject(error);
        } else {
          resolve();
        }
      });
    } catch (error) {
      throw (error as Error);
    }
  });
}

async function publicGenKeyFunc(keyAlias: string, huksOptions: huks.HuksOptions): Promise<string> {
  console.info(`enter promise generateKeyItem`);
  try {
    await generateKeyItem(keyAlias, huksOptions)
      .then(() => {
        console.info(`promise: generateKeyItem success`);
      })
      .catch((error: Error) => {
        console.error(`promise: generateKeyItem failed, ${JSON.stringify(error)}`);
      });
    return 'Success';
  } catch (error) {
    console.error(`promise: generateKeyItem input arg invalid, ${JSON.stringify(error)}`);
    return 'Failed';
  }
}

async function testGenKey(): Promise<string> {
  let ret = await publicGenKeyFunc(keyAlias, huksOptions);
  return ret;
}

function check(): string {
  try {
    /* 1. Generate a key. */
    testGenKey();
    /* 2. Obtain key properties. */
    huks.getKeyItemProperties(keyAlias, emptyOptions, (error, data) => {
      if (error) {
        console.error(`callback: getKeyItemProperties failed, ${JSON.stringify(error)}`);
      } else {
        console.info(`callback: getKeyItemProperties success, data = ${JSON.stringify(data)}`);
      }
    });
    return 'Success';
  } catch (error) {
    console.error(`callback: getKeyItemProperties input arg invalid, ${JSON.stringify(error)}`);
    return 'Failed';
  }
}
```

---
title: "Querying Key Aliases (ArkTS)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/huks-list-aliases-arkts
fileName: huks-list-aliases-arkts
lang: en
section: "Guides and API references > Guides > System > Security > Universal Keystore Kit > Local Key Management > Other Operations > Querying Key Aliases"
updated: "2026-12-02 11:53:32"
---
# Querying Key Aliases (ArkTS)

This topic walks you through on how to query key aliases.

Lite wearables do not support query of key aliases.

The [Group Key](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/huks-group-key-overview) feature is supported since API version 23.

#### How to Develop

1. Initialize the key property set to query the tags of key aliases. Only the tag [HUKS_TAG_AUTH_STORAGE_LEVEL](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-huks#hukstag) is supported.
2. Use [listAliases](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-huks#hukslistaliases12) to query the key aliases.

```
/*
 * The following example uses promise-based APIs to query key aliases.
 */
import { huks } from '@kit.UniversalKeystoreKit';

async function testListAliases() {
  /* 1. Initialize the key property set. */
  let queryProperties: Array<huks.HuksParam> = [
    {
      tag: huks.HuksTag.HUKS_TAG_AUTH_STORAGE_LEVEL,
      value: huks.HuksAuthStorageLevel.HUKS_AUTH_STORAGE_LEVEL_DE
    }
  ];
  let queryOptions: huks.HuksOptions = {
    properties: queryProperties
  };

  try {
    /* 2. Query key aliases. */
    let result: huks.HuksListAliasesReturnResult = await huks.listAliases(queryOptions);
    console.info(`promise: listAliases success, result = ${JSON.stringify(result)}`);
  } catch (error) {
    console.error(`promise: listAliases fail`);
    throw (error as Error);
  }
}
```

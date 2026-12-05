---
title: "Removing Assets in Batches (ArkTS)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/asset-js-batch-remove
fileName: asset-js-batch-remove
lang: en
section: "Guides and API references > Guides > System > Security > Asset Store Kit > Asset Store Kit Development (ArkTS)"
updated: "2026-12-02 11:53:19"
---
# Removing Assets in Batches (ArkTS)

#### Available APIs

Since version 26.0.0, the system provides the asynchronous API [batchRemove](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-asset#assetbatchremove) for you to remove assets in batches.

The following table describes the attributes of **AssetMap** for removing assets in batches.

In the following table, the attributes **ALIAS** and those starting with **DATA_LABEL** are custom asset attributes reserved for services. These attributes are not encrypted. Therefore, do not put sensitive personal data in these attributes.

| Attribute Name (Tag) | Value | Mandatory | Description |
| --- | --- | --- | --- |
| ALIAS | Type: Uint8Array Length: 1-256 bytes | No | Asset alias, which uniquely identifies an asset. |
| REQUIRE_ATTR_ENCRYPTED14+ | Type: boolean | No | Whether to delete encrypted data of service-defined additional information. **true** is to delete the service-defined additional information stored in encrypted form, and **false** is to delete the service-defined additional information stored in unencrypted form. The default value is **false**. |
| GROUP_ID18+ | Type: Uint8Array Length: 7-127 bytes | No | Group to which the asset to be removed belongs. By default, this parameter is not specified. |

#### Constraints

The assets to be removed in batches must have the same [GROUP_ID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-asset#tag) and [REQUIRE_ATTR_ENCRYPTED](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-asset#tag) attributes.

A maximum of 100 assets can be removed in batches.

#### Development Procedure

**Note:**

The following is an example of using the Batch Delete API.

Before deletion, ensure that assets already exist. You can refer to the [guide](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/asset-js-add) to add assets. Otherwise, a NOT_FOUND error (error code 24000002) will be thrown.

Remove two assets whose aliases are demo_alias1 and demo_alias2 in batches.

1. Include the header file and define the tool function.
  ```
  import { asset } from '@kit.AssetStoreKit';
  import { util } from '@kit.ArkTS';
  import { BusinessError } from '@kit.BasicServicesKit';
  
  function stringToArray(str: string): Uint8Array {
    let textEncoder = new util.TextEncoder();
    return textEncoder.encodeInto(str);
  }
  ```
2. Develop the desired feature.
  ```
  let assetsToBeRemoved: asset.AssetMap[] = [];
  let query1: asset.AssetMap = new Map();
  query1.set(asset.Tag.ALIAS, stringToArray('demo_alias1'));
  assetsToBeRemoved.push(query1);
  let query2: asset.AssetMap = new Map();
  query2.set(asset.Tag.ALIAS, stringToArray('demo_alias2'));
  assetsToBeRemoved.push(query2);
  
  try {
    asset.batchRemove(assetsToBeRemoved).then(() => {
      console.info(`Succeeded in batch removing Asset.`);
    }).catch((err: BusinessError) => {
      console.error(`Failed to batch remove Asset. Code is ${err.code}, message is ${err.message}`);
    })
  } catch (error) {
    let err = error as BusinessError;
    console.error(`Failed to batch remove Asset. Code is ${err.code}, message is ${err.message}`);
  }
  ```

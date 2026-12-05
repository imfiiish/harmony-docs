---
title: "Updating an Asset (ArkTS)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/asset-js-update
fileName: asset-js-update
lang: en
section: "Guides and API references > Guides > System > Security > Asset Store Kit > Asset Store Kit Development (ArkTS)"
updated: "2026-12-02 11:53:11"
---
# Updating an Asset (ArkTS)

#### Available APIs

You can use [update(query: AssetMap, attributesToUpdate: AssetMap)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-asset#assetupdate) (asynchronous API) or [updateSync(query: AssetMap, attributesToUpdate: AssetMap)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-asset#assetupdatesync12) (synchronous API) to update an asset.

The following table describes the attributes of **AssetMap** for updating an asset.

In the following table, the attributes **ALIAS** and those containing **DATA_LABEL** are custom asset attributes reserved for services. These attributes are not encrypted. Therefore, do not put sensitive personal data in these attributes.

- Attributes in **query**:
  | Attribute Name (Tag) | Value | Mandatory | Description |
  | --- | --- | --- | --- |
  | ALIAS | Type: Uint8Array Length: 1-256 bytes | Yes | Asset alias, which uniquely identifies an asset. |
  | ACCESSIBILITY | Type: number Value range: see [Accessibility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-asset#accessibility) | No | Access control based on the lock screen status. |
  | REQUIRE_PASSWORD_SET | Type: Boolean | No | Whether the asset is accessible only when a lock screen password is set. The value **true** means to update the asset accessible only when a lock screen password is set. The value **false** means to update the asset that can be accessed regardless of whether a lock screen password is set. |
  | AUTH_TYPE | Type: number Value range: see [AuthType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-asset#authtype) | No | Type of user authentication required for accessing the asset. |
  | SYNC_TYPE | Type: number Value range: see [SyncType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-asset#synctype) | No | Asset sync type. |
  | IS_PERSISTENT | Type: Boolean | No | Whether to retain the asset when the application is uninstalled. The value **true** means to retain the asset even after the application is uninstalled. The value **false** means the opposite. |
  | DATA_LABEL_CRITICAL_1 | Type: Uint8Array, length: 1-2048 bytes. | Optional | Attached information of a key asset. The content is defined by business and has integrity protection. **Note:** In API version 12 and earlier versions, the length is 1-512 bytes. |
  | DATA_LABEL_CRITICAL_2 | Type: Uint8Array, length: 1-2048 bytes. | Optional | Attached information of a key asset. The content is defined by business and has integrity protection. **Note:** In API version 12 and earlier versions, the length is 1-512 bytes. |
  | DATA_LABEL_CRITICAL_3 | Type: Uint8Array, length: 1-2048 bytes. | Optional | Attached information of a key asset. The content is defined by business and has integrity protection. **Note:** In API version 12 and earlier versions, the length is 1-512 bytes. |
  | DATA_LABEL_CRITICAL_4 | Type: Uint8Array, length: 1-2048 bytes. | Optional | Attached information of a key asset. The content is defined by business and has integrity protection. **Note:** In API version 12 and earlier versions, the length is 1-512 bytes. |
  | DATA_LABEL_NORMAL_1 | Type: Uint8Array, length: 1-2048 bytes. | Optional | Attached information of a key asset. The content is defined by business and has no integrity protection. **Note:** In API version 12 and earlier versions, the length is 1-512 bytes. |
  | DATA_LABEL_NORMAL_2 | Type: Uint8Array, length: 1-2048 bytes. | Optional | Attached information of a key asset. The content is defined by business and has no integrity protection. **Note:** In API version 12 and earlier versions, the length is 1-512 bytes. |
  | DATA_LABEL_NORMAL_3 | Type: Uint8Array, length: 1-2048 bytes. | Optional | Attached information of a key asset. The content is defined by business and has no integrity protection. **Note:** In API version 12 and earlier versions, the length is 1-512 bytes. |
  | DATA_LABEL_NORMAL_4 | Type: Uint8Array, length: 1-2048 bytes. | Optional | Attached information of a key asset. The content is defined by business and has no integrity protection. **Note:** In API version 12 and earlier versions, the length is 1-512 bytes. |
  | DATA_LABEL_NORMAL_LOCAL_112+ | Type: Uint8Array Length: 1-2048 bytes | No | Local information attached to the asset. The value is assigned by the service without integrity protection and will not be synced. |
  | DATA_LABEL_NORMAL_LOCAL_212+ | Type: Uint8Array Length: 1-2048 bytes | No | Local information attached to the asset. The value is assigned by the service without integrity protection and will not be synced. |
  | DATA_LABEL_NORMAL_LOCAL_312+ | Type: Uint8Array Length: 1-2048 bytes | No | Local information attached to the asset. The value is assigned by the service without integrity protection and will not be synced. |
  | DATA_LABEL_NORMAL_LOCAL_412+ | Type: Uint8Array Length: 1-2048 bytes | No | Local information attached to the asset. The value is assigned by the service without integrity protection and will not be synced. |
  | REQUIRE_ATTR_ENCRYPTED14+ | Type: Boolean | No | Whether to update encrypted data of service-defined additional information. The value **true** means to update the service-defined additional information stored in encrypted form; the value **false** means to update the service-defined additional information stored in unencrypted form. Default value: **false**. |
  | GROUP_ID18+ | Type: Uint8Array Length: 7-127 bytes | No | Group to which the asset to be updated belongs. By default, the asset that does not belong to any group is updated. |
- Attributes in **attributesToUpdate**:
  | Attribute Name (Tag) | Value | Mandatory | Description |
  | --- | --- | --- | --- |
  | SECRET | Type: Uint8Array Length: 1-1024 bytes | No | Asset in plaintext. |
  | DATA_LABEL_NORMAL_1 | Type: Uint8Array, length: 1-2048 bytes. | Optional | Attached information of the asset. The content is defined by the business and has no integrity protection. **Note:** In API version 12 and earlier versions, the length is 1-512 bytes. |
  | DATA_LABEL_NORMAL_2 | Type: Uint8Array, length: 1-2048 bytes. | Optional | Attached information of the asset. The content is defined by the business and has no integrity protection. **Note:** In API version 12 and earlier versions, the length is 1-512 bytes. |
  | DATA_LABEL_NORMAL_3 | Type: Uint8Array, length: 1-2048 bytes. | Optional | Attached information of the asset. The content is defined by the business and has no integrity protection. **Note:** In API version 12 and earlier versions, the length is 1-512 bytes. |
  | DATA_LABEL_NORMAL_4 | Type: Uint8Array, length: 1-2048 bytes. | Optional | Attached information of the asset. The content is defined by the business and has no integrity protection. **Note:** In API version 12 and earlier versions, the length is 1-512 bytes. |
  | DATA_LABEL_NORMAL_LOCAL_112+ | Type: Uint8Array Length: 1-2048 bytes | No | Local information attached to the asset. The value is assigned by the service without integrity protection and will not be synced. |
  | DATA_LABEL_NORMAL_LOCAL_212+ | Type: Uint8Array Length: 1-2048 bytes | No | Local information attached to the asset. The value is assigned by the service without integrity protection and will not be synced. |
  | DATA_LABEL_NORMAL_LOCAL_312+ | Type: Uint8Array Length: 1-2048 bytes | No | Local information attached to the asset. The value is assigned by the service without integrity protection and will not be synced. |
  | DATA_LABEL_NORMAL_LOCAL_412+ | Type: Uint8Array Length: 1-2048 bytes | No | Local information attached to the asset. The value is assigned by the service without integrity protection and will not be synced. |

#### Example

This module provides asynchronous and synchronous APIs. The following uses the asynchronous APIs as an example. For more information about the APIs, see [@ohos.security.asset (Asset Store Service)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-asset).

For details about how to update an asset in a group, see [Updating an asset in a Group](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/asset-js-group-access-control#updating-an-asset-in-a-group).

Before updating an asset, ensure that the asset exists. For details about how to add an asset, see [Adding an Asset](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/asset-js-add). Otherwise, the **NOT_FOUND** error (24000002) is reported.

Update asset **demo_alias** as follows: change the asset plaintext to **demo_pwd_new** and additional attribute to **demo_label_new**.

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
  let query: asset.AssetMap = new Map();
  query.set(asset.Tag.ALIAS, stringToArray('demo_alias'));
  let attrsToUpdate: asset.AssetMap = new Map();
  attrsToUpdate.set(asset.Tag.SECRET, stringToArray('demo_pwd_new'));
  attrsToUpdate.set(asset.Tag.DATA_LABEL_NORMAL_1, stringToArray('demo_label_new'));
  try {
    asset.update(query, attrsToUpdate).then(() => {
      console.info(`Succeeded in updating Asset.`);
      // ...
    }).catch((err: BusinessError) => {
      console.error(`Failed to update Asset. Code is ${err.code}, message is ${err.message}`);
      // ...
    });
  } catch (error) {
    let err = error as BusinessError;
    console.error(`Failed to update Asset. Code is ${err.code}, message is ${err.message}`);
    // ...
  }
  ```

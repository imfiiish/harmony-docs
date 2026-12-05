---
title: "Updating Assets in Batches (ArkTS)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/asset-js-batch-update
fileName: asset-js-batch-update
lang: en
section: "Guides and API references > Guides > System > Security > Asset Store Kit > Asset Store Kit Development (ArkTS)"
updated: "2026-12-02 11:53:20"
---
# Updating Assets in Batches (ArkTS)

#### Available APIs

Since version 26.0.0, the system provides the asynchronous API [batchUpdate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-asset#assetbatchupdate) for you to update assets in batches.

The following table describes the attributes of **AssetMap** for updating assets in batches.

In the following table, the attributes **ALIAS** and those starting with **DATA_LABEL** are custom asset attributes reserved for services. These attributes are not encrypted. Therefore, do not put sensitive personal data in these attributes.

- Attributes in **sourceAttributes**:
  | Attribute Name (Tag) | Attribute Content (Value) | Required | Remarks |
  | --- | --- | --- | --- |
  | ALIAS | Type: Uint8Array, length 1-256 bytes. | Required | Alias of the asset, which is the unique index of each asset. |
  | ACCESSIBILITY | Type: number. For the value range, see [Accessibility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-asset#accessibility). | Optional | Access control based on the lock screen status. |
  | REQUIRE_PASSWORD_SET | Type: boolean. | Optional | Whether the asset can be accessed only when a lock screen password is set. The value **true** indicates updating assets that can be accessed only when the user has set a lock screen password; the value **false** indicates updating assets that can be accessed regardless of whether the user has set a lock screen password. |
  | AUTH_TYPE | Type: number. For the value range, see [AuthType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-asset#authtype). | Optional | Type of user authentication required to access the asset. |
  | SYNC_TYPE | Type: number. For the value range, see [SyncType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-asset#synctype). | Optional | Synchronization type supported by the asset. |
  | IS_PERSISTENT | Type: boolean. | Optional | Whether to retain the asset when the application is uninstalled. The value **true** indicates updating assets that are retained after the application is uninstalled; the value **false** indicates updating assets that are deleted after the application is uninstalled. |
  | DATA_LABEL_CRITICAL_1 | Type: Uint8Array, length 1-2048 bytes. | Optional | Attached information of the asset. The content is customized by business and has integrity protection. **Note:** In API version 12 and earlier versions, the length is 1-512 bytes. |
  | DATA_LABEL_CRITICAL_2 | Type: Uint8Array, length 1-2048 bytes. | Optional | Attached information of the asset. The content is customized by business and has integrity protection. **Note:** In API version 12 and earlier versions, the length is 1-512 bytes. |
  | DATA_LABEL_CRITICAL_3 | Type: Uint8Array, length 1-2048 bytes. | Optional | Attached information of the asset. The content is customized by business and has integrity protection. **Note:** In API version 12 and earlier versions, the length is 1-512 bytes. |
  | DATA_LABEL_CRITICAL_4 | Type: Uint8Array, length 1-2048 bytes. | Optional | Attached information of the asset. The content is customized by business and has integrity protection. **Note:** In API version 12 and earlier versions, the length is 1-512 bytes. |
  | DATA_LABEL_NORMAL_1 | Type: Uint8Array, length 1-2048 bytes. | Optional | Attached information of the asset. The content is customized by business and has no integrity protection. **Note:** In API version 12 and earlier versions, the length is 1-512 bytes. |
  | DATA_LABEL_NORMAL_2 | Type: Uint8Array, length 1-2048 bytes. | Optional | Attached information of the asset. The content is customized by business and has no integrity protection. **Note:** In API version 12 and earlier versions, the length is 1-512 bytes. |
  | DATA_LABEL_NORMAL_3 | Type: Uint8Array, length 1-2048 bytes. | Optional | Attached information of the asset. The content is customized by business and has no integrity protection. **Note:** In API version 12 and earlier versions, the length is 1-512 bytes. |
  | DATA_LABEL_NORMAL_4 | Type: Uint8Array, length 1-2048 bytes. | Optional | Attached information of the asset. The content is customized by business and has no integrity protection. **Note:** In API version 12 and earlier versions, the length is 1-512 bytes. |
  | DATA_LABEL_NORMAL_LOCAL_112+ | Type: Uint8Array, length 1-2048 bytes. | Optional | Local information attached to the asset. The content is customized by business and has no integrity protection. This information will not be synchronized. |
  | DATA_LABEL_NORMAL_LOCAL_212+ | Type: Uint8Array, length 1-2048 bytes. | Optional | Local information attached to the asset. The content is customized by business and has no integrity protection. This information will not be synchronized. |
  | DATA_LABEL_NORMAL_LOCAL_312+ | Type: Uint8Array, length 1-2048 bytes. | Optional | Local information attached to the asset. The content is customized by business and has no integrity protection. This information will not be synchronized. |
  | DATA_LABEL_NORMAL_LOCAL_412+ | Type: Uint8Array, length 1-2048 bytes. | Optional | Local information attached to the asset. The content is customized by business and has no integrity protection. This information will not be synchronized. |
  | REQUIRE_ATTR_ENCRYPTED14+ | Type: boolean. | Optional | Whether to update data whose business-customized attached information is encrypted. The value **true** indicates updating data whose business-customized attached information is stored encrypted; the value **false** indicates updating data whose business-customized attached information is stored unencrypted. The default value is **false**. |
  | GROUP_ID18+ | Type: Uint8Array, length 7-127 bytes. | Optional | Group to which the asset to be updated belongs. By default, assets that do not belong to any group are updated. |
- Attributes in **destAttributes**:
  | Attribute Name (Tag) | Value | Mandatory | Description |
  | --- | --- | --- | --- |
  | SECRET | Type: Uint8Array Length: 1-1024 bytes | No | Asset in plaintext. |
  | DATA_LABEL_NORMAL_1 | The type is Uint8Array, and the length is 1 to 2048 bytes. | Optional | Attached information of the asset. The content is defined by the service and has no integrity protection. **Note:** In API version 12 and earlier versions, the length is 1 to 512 bytes. |
  | DATA_LABEL_NORMAL_2 | The type is Uint8Array, and the length is 1 to 2048 bytes. | Optional | Attached information of the asset. The content is defined by the service and has no integrity protection. **Note:** In API version 12 and earlier versions, the length is 1 to 512 bytes. |
  | DATA_LABEL_NORMAL_3 | The type is Uint8Array, and the length is 1 to 2048 bytes. | Optional | Attached information of the asset. The content is defined by the service and has no integrity protection. **Note:** In API version 12 and earlier versions, the length is 1 to 512 bytes. |
  | DATA_LABEL_NORMAL_4 | The type is Uint8Array, and the length is 1 to 2048 bytes. | Optional | Attached information of the asset. The content is defined by the service and has no integrity protection. **Note:** In API version 12 and earlier versions, the length is 1 to 512 bytes. |
  | DATA_LABEL_NORMAL_LOCAL_112+ | Type: Uint8Array Length: 1-2048 bytes | No | Local information attached to the asset. The value is assigned by the service without integrity protection and will not be synced. |
  | DATA_LABEL_NORMAL_LOCAL_212+ | Type: Uint8Array Length: 1-2048 bytes | No | Local information attached to the asset. The value is assigned by the service without integrity protection and will not be synced. |
  | DATA_LABEL_NORMAL_LOCAL_312+ | Type: Uint8Array Length: 1-2048 bytes | No | Local information attached to the asset. The value is assigned by the service without integrity protection and will not be synced. |
  | DATA_LABEL_NORMAL_LOCAL_412+ | Type: Uint8Array Length: 1-2048 bytes | No | Local information attached to the asset. The value is assigned by the service without integrity protection and will not be synced. |

#### Constraints

The assets to be updated in batches must have the same [GROUP_ID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-asset#tag) and [REQUIRE_ATTR_ENCRYPTED](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-asset#tag) attributes.

A maximum of 100 assets can be updated in batches.

#### Development Procedure

The following is an example of using the batch update API.

Before updating an asset, ensure that the asset exists. For details about how to add an asset, see [Adding an Asset](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/asset-js-add). Otherwise, the **NOT_FOUND** error (24000002) is reported.

Update two assets in batches. Update the plaintext of the assets whose aliases are **demo_alias1** and **demo_alias2** to **demo_pwd_new1** and **demo_pwd_new2**, respectively.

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
  let srcAttrs: asset.AssetMap[] = [];
  let srcAttr1: asset.AssetMap = new Map();
  srcAttr1.set(asset.Tag.ALIAS, stringToArray('demo_alias1'));
  srcAttrs.push(srcAttr1);
  let srcAttr2: asset.AssetMap = new Map();
  srcAttr2.set(asset.Tag.ALIAS, stringToArray('demo_alias2'));
  srcAttrs.push(srcAttr2);
  
  let destAttrs: asset.AssetMap[] = [];
  let destAttr1: asset.AssetMap = new Map();
  destAttr1.set(asset.Tag.SECRET, stringToArray('demo_pwd_new1'));
  destAttrs.push(destAttr1);
  let destAttr2: asset.AssetMap = new Map();
  destAttr2.set(asset.Tag.SECRET, stringToArray('demo_pwd_new2'));
  destAttrs.push(destAttr2);
  
  try {
    asset.batchUpdate(srcAttrs, destAttrs).then((res: asset.BatchResult) => {
      console.info(`Succeeded in batch updating Asset, failedCount: ${res.failedCount}`);
      if (res.failedCount > 0) {
        for (let i = 0; i < res.failedErrorInfos.length; i++) {
          console.error(`Failed to update Asset at index ${res.failedErrorInfos[i].index},
            errCode: ${res.failedErrorInfos[i].errCode}, message: ${res.failedErrorInfos[i].message}`);
        }
      }
    }).catch((err: BusinessError) => {
      console.error(`Failed to batch update Asset. Code is ${err.code}, message is ${err.message}`);
    })
  } catch (error) {
    let err = error as BusinessError;
    console.error(`Failed to batch update Asset. Code is ${err.code}, message is ${err.message}`);
  }
  ```

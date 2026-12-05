---
title: "Adding an Asset (ArkTS)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/asset-js-add
fileName: asset-js-add
lang: en
section: "Guides and API references > Guides > System > Security > Asset Store Kit > Asset Store Kit Development (ArkTS)"
updated: "2026-12-02 11:52:54"
---
# Adding an Asset (ArkTS)

#### Available APIs

You can use [add(attributes: AssetMap)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-asset#assetadd), an asynchronous API, or [addSync(attributes: AssetMap)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-asset#assetaddsync12), a synchronous API, to add an asset.

The following table describes the attributes of **AssetMap** for adding an asset.

In the following table, the attributes **ALIAS** and those starting with **DATA_LABEL** are custom asset attributes reserved for services. These attributes are not encrypted. Therefore, do not put sensitive personal data in these attributes.

| Attribute Name (Tag) | Value | Mandatory | Description |
| --- | --- | --- | --- |
| SECRET | Type: Uint8Array Length: 1-1024 bytes | Yes | Asset in plaintext. |
| ALIAS | Type: Uint8Array Length: 1-256 bytes | Yes | Asset alias, which uniquely identifies an asset. |
| ACCESSIBILITY | Type: number Value range: see [Accessibility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-asset#accessibility) | No | Access control based on whether the screen is locked. The default value is **DEVICE_FIRST_UNLOCKED**, indicating that the asset can be accessed after the device is unlocked for the first time. |
| REQUIRE_PASSWORD_SET | Type: boolean | No | Whether the asset is accessible only when a lock screen password is set. The value **true** means that the asset can be accessed only when the user sets a lock screen password. The value **false** means that the asset can be accessed regardless of whether the user sets a lock screen password. The default value is **false**. |
| AUTH_TYPE | Type: number Value range: see [AuthType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-asset#authtype) | No | User authentication type required for accessing an asset. The default value is **NONE**, indicating that user authentication is not required before the user accesses an asset. |
| SYNC_TYPE | Type: number Value range: see [SyncType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-asset#synctype) | No | Sync type supported by the asset. The default value is **NEVER**, indicating that the asset cannot be synced. |
| IS_PERSISTENT | Type: boolean | No | Whether to retain the asset when the application is uninstalled. The value **true** means to retain the asset when the application is uninstalled; the value **false** means the opposite. The default value is **false**. **NOTE**: If this parameter is set, the application must [apply for](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/declare-permissions) the ohos.permission.STORE_PERSISTENT_DATA permission. |
| DATA_LABEL_CRITICAL_1 | Type: Uint8Array, length: 1-2048 bytes. | Optional | Attached information of an asset. The content is defined by the service and has integrity protection. **Note:** In API version 12 and earlier, the length is 1-512 bytes. |
| DATA_LABEL_CRITICAL_2 | Type: Uint8Array, length: 1-2048 bytes. | Optional | Attached information of an asset. The content is defined by the service and has integrity protection. **Note:** In API version 12 and earlier, the length is 1-512 bytes. |
| DATA_LABEL_CRITICAL_3 | Type: Uint8Array, length: 1-2048 bytes. | Optional | Attached information of an asset. The content is defined by the service and has integrity protection. **Note:** In API version 12 and earlier, the length is 1-512 bytes. |
| DATA_LABEL_CRITICAL_4 | Type: Uint8Array, length: 1-2048 bytes. | Optional | Attached information of an asset. The content is defined by the service and has integrity protection. **Note:** In API version 12 and earlier, the length is 1-512 bytes. |
| DATA_LABEL_NORMAL_1 | Type: Uint8Array, length: 1-2048 bytes. | Optional | Attached information of an asset. The content is defined by the service and has no integrity protection. **Note:** In API version 12 and earlier, the length is 1-512 bytes. |
| DATA_LABEL_NORMAL_2 | Type: Uint8Array, length: 1-2048 bytes. | Optional | Attached information of an asset. The content is defined by the service and has no integrity protection. **Note:** In API version 12 and earlier, the length is 1-512 bytes. |
| DATA_LABEL_NORMAL_3 | Type: Uint8Array, length: 1-2048 bytes. | Optional | Attached information of an asset. The content is defined by the service and has no integrity protection. **Note:** In API version 12 and earlier, the length is 1-512 bytes. |
| DATA_LABEL_NORMAL_4 | Type: Uint8Array, length: 1-2048 bytes. | Optional | Attached information of an asset. The content is defined by the service and has no integrity protection. **Note:** In API version 12 and earlier, the length is 1-512 bytes. |
| DATA_LABEL_NORMAL_LOCAL_112+ | Type: Uint8Array Length: 1-2048 bytes | No | Local information attached to the asset. The value is defined by the service without integrity protection and will not be synced. |
| DATA_LABEL_NORMAL_LOCAL_212+ | Type: Uint8Array Length: 1-2048 bytes | No | Local information attached to the asset. The value is defined by the service without integrity protection and will not be synced. |
| DATA_LABEL_NORMAL_LOCAL_312+ | Type: Uint8Array Length: 1-2048 bytes | No | Local information attached to the asset. The value is defined by the service without integrity protection and will not be synced. |
| DATA_LABEL_NORMAL_LOCAL_412+ | Type: Uint8Array Length: 1-2048 bytes | No | Local information attached to the asset. The value is defined by the service without integrity protection and will not be synced. |
| CONFLICT_RESOLUTION | Type: number Value range: see [ConflictResolution](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-asset#conflictresolution) | No | Conflict (for example, duplicate aliases) resolution when an asset is added. The default value is **THROW_ERROR**, indicating that an exception is thrown for subsequent processing by the service. |
| REQUIRE_ATTR_ENCRYPTED14+ | Type: boolean | No | Whether to encrypt the additional asset information customized by the service. The value **true** means to encrypt the additional asset information customized by the service; the value **false** means the opposite. The default value is **false**. |
| GROUP_ID18+ | Type: Uint8Array Length: 7-127 bytes | No | Group to which the asset to be added belongs. By default, the newly added asset does not belong to any group. |
| WRAP_TYPE18+ | Type: number Value range: see [WrapType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-asset#wraptype18) | No | Encrypted import/export type supported by the asset. The default value is **NEVER**, indicating that encrypted import/export is not supported. |

#### Constraints

- Alias-based access
  Assets are stored in the ASSET database in ciphertext and uniquely identified by the service identity and alias. The alias of each asset must be unique.
- Custom service data storage
  Asset Store Kit provides 12 custom attributes starting with **DATA_LABEL** for services. If the 12 custom attributes are used, you can combine multiple data segments in a certain format (for example, JSON) into an attribute of this kit.
  Asset Store Kit protects the integrity of the attributes starting with **DATA_LABEL_CRITICAL**. These attributes cannot be changed once written.

#### Example

This module provides asynchronous and synchronous APIs. The following uses the asynchronous APIs as an example. For more information about the APIs, see [Asset Store Service](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-asset).

For details about how to add an asset to a group, see [Adding an Asset to a Group](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/asset-js-group-access-control#adding-an-asset-to-a-group).

Add an asset that is accessible when the user unlocks the device for the first time. The asset includes password **demo_pwd**, alias **demo_alias**, and additional information **demo_label**.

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
  let attr: asset.AssetMap = new Map();
  attr.set(asset.Tag.SECRET, stringToArray('demo_pwd'));
  attr.set(asset.Tag.ALIAS, stringToArray('demo_alias'));
  attr.set(asset.Tag.ACCESSIBILITY, asset.Accessibility.DEVICE_FIRST_UNLOCKED);
  attr.set(asset.Tag.DATA_LABEL_NORMAL_1, stringToArray('demo_label'));
  try {
    asset.add(attr).then(() => {
      console.info(`Succeeded in adding Asset.`);
      // ...
    }).catch((err: BusinessError) => {
      console.error(`Failed to add Asset. Code is ${err.code}, message is ${err.message}`);
      // ...
    })
  } catch (error) {
    let err = error as BusinessError;
    console.error(`Failed to add Asset. Code is ${err.code}, message is ${err.message}`);
    // ...
  }
  ```

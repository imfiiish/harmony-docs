---
title: "@ohos.data.commonType (Common Data Types)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-data-commontype
fileName: js-apis-data-commontype
lang: en
section: "Guides and API references > API references > Application Framework > ArkData > ArkTS APIs"
updated: "2026-12-02 11:55:23"
---
# @ohos.data.commonType (Common Data Types)

The common data type (commonType) is a general data type in data management. It provides basic data types such as asset status enums, asset information, and key-value pair storage, used to support unified representation and transfer of data in distributed data management scenarios.

The initial APIs of this module are supported since API version 11. Newly added APIs will be marked with a superscript to indicate their earliest API version.

#### Modules to Import

```
import { commonType } from '@kit.ArkData';
```

#### AssetStatus

Enumerates the asset statuses. Use the enum name rather than the enum value.

**System capability**: SystemCapability.DistributedDataManager.CommonType

| Name | Value | Description |
| --- | --- | --- |
| ASSET_NORMAL | 1 | The asset is in normal status. |
| ASSET_INSERT | 2 | The asset is to be inserted to the cloud. |
| ASSET_UPDATE | 3 | The asset is to be updated to the cloud. |
| ASSET_DELETE | 4 | The asset is to be deleted from the cloud. |
| ASSET_ABNORMAL | 5 | The asset is in abnormal status. |
| ASSET_DOWNLOADING | 6 | The asset is being downloaded to a local device. |

#### Asset

Represents asset (such as a file, image, or video) information. For details, see the sample code in [Using Distributed Data Objects in Cross-Device Migration](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/data-sync-of-distributed-data-object#using-distributed-data-objects-in-cross-device-migration).

**System capability**: SystemCapability.DistributedDataManager.CommonType

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| name | string | No | No | Asset name. |
| uri | string | No | No | Asset URI, which is an absolute path in the system. |
| path | string | No | No | Application sandbox path of the asset. |
| createTime | string | No | No | Time when the asset was created. |
| modifyTime | string | No | No | Time when the asset was last modified. |
| size | string | No | No | Size of the space occupied by the asset, in bytes (a non-negative integer). |
| status | [AssetStatus](#assetstatus) | No | Yes | Asset status. The default value is **ASSET_NORMAL**. |

#### Assets

type Assets = Array<Asset>

Represents an array of [Assets](#asset).

**System capability**: SystemCapability.DistributedDataManager.CommonType

| Type | Description |
| --- | --- |
| Array<[Asset](#asset)> | Array of assets. |

#### ValueType

type ValueType = null | number | string | boolean | Uint8Array | Asset | Assets

Defines the types of the value in a KV pair. The type varies with the parameter function.

**System capability**: SystemCapability.DistributedDataManager.CommonType

| Type | Description |
| --- | --- |
| null | The value is null. |
| number | The value is a number. |
| string | The value is a string. |
| boolean | The value is true or false. |
| Uint8Array | The value is a Uint8 array. |
| Asset | The value is an [Asset](#asset). |
| Assets | The value is an array of [Assets](#assets). |

#### ValuesBucket

type ValuesBucket = Record<string, ValueType>

Defines the types of the key and value in a KV pair. This type is not concurrency-safe. If a **ValuesBucket** instance is operated by multiple threads at the same time in an application, use a lock for it.

**System capability**: SystemCapability.DistributedDataManager.CommonType

| Type | Description |
| --- | --- |
| Record<string, [ValueType](#valuetype)> | Types of the key and value in a KV pair. The key type is string, and the value type is [ValueType](#valuetype). |

---
title: "@ohos.data.cloudData (Device-Cloud Service)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-data-clouddata
fileName: js-apis-data-clouddata
lang: en
section: "Guides and API references > API references > Application Framework > ArkData > ArkTS APIs"
updated: "2026-12-02 11:55:57"
---
# @ohos.data.cloudData (Device-Cloud Service)

The Device-Cloud Service provides device-cloud strategy capabilities.

The device-cloud strategy provides the capability of configuring device-cloud synchronization policies.

- The initial APIs of this module are supported since API version 12. Newly added APIs will be marked with a superscript to indicate their earliest API version.

#### Modules to Import

```
import { cloudData } from '@kit.ArkData';
```

#### StrategyType

Enumerates the cloud sync strategy types.

**System capability:** SystemCapability.DistributedDataManager.CloudSync.Client

| Name | Value | Description |
| --- | --- | --- |
| NETWORK | 0 | Synchronization over the network. |

#### NetWorkStrategy

Enumerates the network policy parameters.

**System capability:** SystemCapability.DistributedDataManager.CloudSync.Client

| Name | Value | Description |
| --- | --- | --- |
| WIFI | 1 | Wi-Fi network policy. |
| CELLULAR | 2 | Cellular network policy. |

#### AutoSyncTriggerMode

Enumerates the trigger modes of automatic synchronization.

**Since:** 26.0.0

**System capability:** SystemCapability.DistributedDataManager.CloudSync.Client

**Model restriction:** This API can be used only in the stage model.

| Name | Value | Description |
| --- | --- | --- |
| ACCOUNT_LOGIN | 0 | Account login trigger mode. |
| CLOUD_SWITCH_ON | 1 | Sync switch trigger mode. |
| NETWORK_RECOVER | 2 | Trigger mode after network recovery. |
| CLOUD_DATA_CHANGE | 3 | Cloud data change trigger mode. |
| USER_CHANGE | 4 | User change trigger mode. |

#### AutoSyncTriggerInfo

Defines the automatic synchronization trigger information.

**Since:** 26.0.0

**System capability:** SystemCapability.DistributedDataManager.CloudSync.Client

**Model restriction:** This API can be used only in the stage model.

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| mode | [AutoSyncTriggerMode](#autosynctriggermode) | No | No | Automatic synchronization trigger mode. |

#### cloudData.setCloudStrategy

setCloudStrategy(strategy: StrategyType, param?: Array<commonType.ValueType>): Promise<void>

Sets the cloud sync strategy of the application itself. This API uses a promise to return the result.

**System capability:** SystemCapability.DistributedDataManager.CloudSync.Client

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| strategy | [StrategyType](#strategytype) | Yes | Type of the strategy to configure. |
| param | Array<[commonType.ValueType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-data-commontype#valuetype)> | No | Strategy parameter, of the Array<commonType.ValueType> type. The actual value passed in is a [NetWorkStrategy](#networkstrategy) enum value, which can be WIFI or CELLULAR. By default, both the Wi-Fi and cellular network strategies are supported. |

**Returns**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error Codes**

For details about the error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| **ID** | **Error Message** |
| --- | --- |
| 401 | Parameter error. Possible causes: 1. Mandatory parameters are left unspecified; 2. Incorrect parameter types; 3. Parameter verification failed. |
| 801 | Capability not supported. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

// Sync over WIFI only.
cloudData.setCloudStrategy(cloudData.StrategyType.NETWORK, [cloudData.NetWorkStrategy.WIFI]).then(() => {
  console.info('Succeeded in setting the cloud strategy');
}).catch((err: BusinessError) => {
  console.error(`Failed to set cloud strategy. Code: ${err.code}, message: ${err.message}`);
});
```

#### cloudData.onAutoSyncTrigger

onAutoSyncTrigger(observer: Callback<AutoSyncTriggerInfo>): void

Registers the auto sync trigger event notification when device-cloud sync is enabled and automatic sync is disabled for the application. When the auto trigger condition is met, the callback function is invoked.

**Since:** 26.0.0

**System capability:** SystemCapability.DistributedDataManager.CloudSync.Client

**Model restriction:** This API can be used only in the stage model.

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| observer | Callback<[AutoSyncTriggerInfo](#autosynctriggerinfo)> | Yes | Callback invoked to return the auto sync trigger information. |

**Error Codes**

For details about the error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 801 | Capability not supported. |

**Example**

```
function autoSyncTriggerObserver(info: cloudData.AutoSyncTriggerInfo) {
  console.info(`Auto sync triggered, mode: ${info.mode}`);
}

cloudData.onAutoSyncTrigger(autoSyncTriggerObserver);
```

#### cloudData.offAutoSyncTrigger

offAutoSyncTrigger(observer?: Callback<AutoSyncTriggerInfo>): void

Unsubscribes from the auto sync trigger event notification.

**Since:** 26.0.0

**System capability:** SystemCapability.DistributedDataManager.CloudSync.Client

**Model restriction:** This API can be used only in the stage model.

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| observer | Callback<[AutoSyncTriggerInfo](#autosynctriggerinfo)> | No | Callback for the auto sync trigger event. If observer is passed in, the subscription of the specified callback is canceled; if observer is not passed in, all registered subscriptions are canceled. |

**Error codes**

For details about the error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 801 | Capability not supported. |

**Example**

```
function autoSyncTriggerObserver(info: cloudData.AutoSyncTriggerInfo) {
  console.info(`Auto sync triggered, mode: ${info.mode}`);
}

// Subscribe.
cloudData.onAutoSyncTrigger(autoSyncTriggerObserver);

// Cancel the specified subscription.
cloudData.offAutoSyncTrigger(autoSyncTriggerObserver);

// Cancel all subscriptions.
cloudData.offAutoSyncTrigger();
```

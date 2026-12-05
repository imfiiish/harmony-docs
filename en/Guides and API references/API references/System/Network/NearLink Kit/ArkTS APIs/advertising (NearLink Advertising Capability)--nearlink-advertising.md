---
title: "advertising (NearLink Advertising Capability)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/nearlink-advertising
fileName: nearlink-advertising
lang: en
section: "Guides and API references > API references > System > Network > NearLink Kit > ArkTS APIs"
updated: "2026-12-02 12:01:30"
---
# advertising (NearLink Advertising Capability)

This module provides Nearlink advertising functions, including starting and stopping advertising as well as subscribing to the advertising status.

**Since:** 5.0.1(13)

#### Modules to Import

```
import { advertising } from '@kit.NearLinkKit';
```

#### AdvertisingParams

Parameters carried during advertising.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.Communication.NearLink.Core

**Since:** 5.0.1(13)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| advertisingSettings | [AdvertisingSettings](#advertisingsettings) | No | No | Advertising settings. |
| advertisingData | [AdvertisingData](#advertisingdata) | No | No | Advertising data packets. |

#### AdvertisingSettings

Advertising settings.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.Communication.NearLink.Core

**Since:** 5.0.1(13)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| interval | number | No | Yes | Advertising interval. The value ranges from 160 to 16777215, in slots. The default value is **5000**. One slot is equal to 0.125 milliseconds. Example: 5000 slots = 625 ms. |
| power | [TxPowerMode](#txpowermode) | No | Yes | Advertising transmission power. If it is not set, the default value **ADV_TX_POWER_LOW** will be used. |
| isConnectable | boolean | No | Yes | **true**: Advertising is connectable. **false**: Advertising is not connectable. The default value is **true**. |

#### AdvertisingData

Advertising data packets.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.Communication.NearLink.Core

**Since:** 5.0.1(13)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| serviceUuids | Array<string> | No | Yes | Service UUID list. By default, this field is not carried if it is not set. For details about the UUID format, please refer to [UUID Format for a Standard NearLink Service](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/nearlink-faq#uuid-format-for-a-standard-nearlink-service). |
| manufacturerData | Array<[ManufacturerData](#manufacturerdata)> | No | Yes | Manufacturer data. By default, this field is not carried if it is not set. |
| serviceData | Array<[ServiceData](#servicedata)> | No | Yes | Service data. By default, this field is not carried if it is not set. |
| includeDeviceName | boolean | No | Yes | Indicates whether the advertising data contains the local device name. **true**: yes. **false**: no. The default value is **false**. |

#### ManufacturerData

Manufacturer data.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.Communication.NearLink.Core

**Since:** 5.0.1(13)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| manufacturerId | number | No | No | Manufacturer ID. The value range is [1, 65535]. |
| manufacturerData | ArrayBuffer | No | No | Manufacturer data. |

#### ServiceData

Service-related data.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.Communication.NearLink.Core

**Since:** 5.0.1(13)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| serviceUuid | string | No | No | Service UUID. For details about the UUID format, please refer to [UUID Format for a Standard NearLink Service](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/nearlink-faq#uuid-format-for-a-standard-nearlink-service). |
| serviceData | ArrayBuffer | No | No | Service data. |

#### AdvertisingStateChangeInfo

Advertising status change information.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.Communication.NearLink.Core

**Since:** 5.0.1(13)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| advertisingId | number | No | No | Advertising ID. The value ranges from 0 to 255. |
| state | [AdvertisingState](#advertisingstate) | No | No | Current advertising status. |

#### TxPowerMode

Advertising transmit power mode, which is an enumerated value.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.Communication.NearLink.Core

**Since:** 5.0.1(13)

| Name | Value | Description |
| --- | --- | --- |
| ADV_TX_POWER_LOW | 1 | Low power consumption mode. |
| ADV_TX_POWER_MEDIUM | 2 | Medium power consumption mode. |
| ADV_TX_POWER_HIGH | 3 | High power consumption mode. |

#### AdvertisingState

Enumerated values of advertising statuses.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.Communication.NearLink.Core

**Since:** 5.0.1(13)

| Name | Value | Description |
| --- | --- | --- |
| STARTED | 1 | Advertising has been started. |
| STOPPED | 2 | Advertising has been stopped. |

#### startAdvertising

startAdvertising(advertisingParams: AdvertisingParams): Promise<number>

Starts NearLink advertising. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.ACCESS_NEARLINK

**System capability:** SystemCapability.Communication.NearLink.Core

**Since:** 5.0.1(13)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| advertisingParams | [AdvertisingParams](#advertisingparams) | Yes | Advertising-related parameters. |

**Returns:**

| Type | Description |
| --- | --- |
| Promise<number> | Promise used to return the advertising ID. An advertising ID is a unique identifier value randomly allocated. |

**Error codes:**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-nearlink).

| ID | Error Message |
| --- | --- |
| 201 | Permission verification failed. The application does not have the permission required to call the API. |
| 401 | [Sync/Async] Parameter error. Possible causes: 1. Mandatory parameters are left unspecified; 2. Incorrect parameter types; 3. Parameter verification failed. |
| 801 | Capability not supported. Possible causes: 1. The hardware does not support the capability; 2. The chip does not support the capability; 3. A dependent service feature is not supported. |
| 1009700003 | NearLink is off. |
| 1009700099 | Operation failed. |

**Example:**

```
import { advertising } from '@kit.NearLinkKit';
import { BusinessError } from '@kit.BasicServicesKit';

let manufactureValueBuffer = new Uint8Array(4);
manufactureValueBuffer[0] = 1;
manufactureValueBuffer[1] = 2;
manufactureValueBuffer[2] = 3;
manufactureValueBuffer[3] = 4;
let serviceValueBuffer = new Uint8Array(4);
serviceValueBuffer[0] = 4;
serviceValueBuffer[1] = 6;
serviceValueBuffer[2] = 7;
serviceValueBuffer[3] = 8;
console.info('manufactureValueBuffer = ' + JSON.stringify(manufactureValueBuffer));
console.info('serviceValueBuffer = ' + JSON.stringify(serviceValueBuffer));
let setting: advertising.AdvertisingSettings = {
  interval:5000,
  power:advertising.TxPowerMode.ADV_TX_POWER_LOW
};
let manufactureDataUnit: advertising.ManufacturerData = {
  manufacturerId:4567,
  manufacturerData:manufactureValueBuffer.buffer
};
let serviceDataUnit: advertising.ServiceData = {
  serviceUuid:'37bea880-fc70-11ea-b720-000000001234',
  serviceData:serviceValueBuffer.buffer
};
let advData: advertising.AdvertisingData = {
  serviceUuids:['37bea880-fc70-11ea-b720-000000001234'],
  manufacturerData:[manufactureDataUnit],
  serviceData:[serviceDataUnit]
};
let advertisingParams: advertising.AdvertisingParams = {
  advertisingSettings: setting,
  advertisingData: advData
};
let advId = -1;
try {
  advertising.startAdvertising(advertisingParams).then((advertisingId:number) => {
    advId = advertisingId;
    console.info('advertising id:' + JSON.stringify(advId));
  }).catch ((err: BusinessError) => {
    console.error('errCode: ' + err.code + ', errMessage: ' + err.message);
  });
} catch (err) {
  console.error('errCode: ' + (err as BusinessError).code + ', errMessage: ' + (err as BusinessError).message);
}
```

#### stopAdvertising

stopAdvertising(advertisingId: number): Promise<void>

Stops NearLink advertising. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.ACCESS_NEARLINK

**System capability:** SystemCapability.Communication.NearLink.Core

**Since:** 5.0.1(13)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| advertisingId | number | Yes | Advertising ID, which is obtained when advertising is started. The value ranges from 0 to 255. |

**Returns:**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes:**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-nearlink).

| ID | Error Message |
| --- | --- |
| 201 | Permission verification failed. The application does not have the permission required to call the API. |
| 401 | [Sync/Async] Parameter error. Possible causes: 1. Mandatory parameters are left unspecified; 2. Incorrect parameter types; 3. Parameter verification failed. |
| 801 | Capability not supported. Possible causes: 1. The hardware does not support the capability; 2. The chip does not support the capability; 3. A dependent service feature is not supported. |
| 1009700003 | NearLink is off. |
| 1009700099 | Operation failed. |

**Example:**

```
import { advertising } from '@kit.NearLinkKit';
import { BusinessError } from '@kit.BasicServicesKit';

try {
  let advId: number = 1; // advId is obtained when advertising is started. For details, please refer to return values of the startAdvertising API.
  advertising.stopAdvertising(advId).then(() => {
    console.info('stop advertising success');
  }).catch ((err: BusinessError) => {
    console.error('errCode: ' + err.code + ', errMessage: ' + err.message);
  });
} catch (err) {
  console.error('errCode: ' + (err as BusinessError).code + ', errMessage: ' + (err as BusinessError).message);
}
```

#### on( 'advertisingStateChange')

on(type: 'advertisingStateChange', callback: Callback<AdvertisingStateChangeInfo>): void

Subscribes to the NearLink advertising status change event. This API uses an asynchronous callback to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.ACCESS_NEARLINK

**System capability:** SystemCapability.Communication.NearLink.Core

**Since:** 5.0.1(13)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event type. The value **'advertisingStateChange'** indicates a NearLink advertising status change event. This event is triggered when [advertising.startAdvertising](#startadvertising) or [advertising.stopAdvertising](#stopadvertising) is called. |
| callback | Callback<[AdvertisingStateChangeInfo](#advertisingstatechangeinfo)> | Yes | Callback used to return the advertising status change data. |

**Error codes:**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-nearlink).

| ID | Error Message |
| --- | --- |
| 201 | Permission verification failed. The application does not have the permission required to call the API. |
| 801 | Capability not supported. Possible causes: 1. The hardware does not support the capability; 2. The chip does not support the capability; 3. A dependent service feature is not supported. |

**Example:**

```
import { advertising } from '@kit.NearLinkKit';
import { BusinessError } from '@kit.BasicServicesKit';

let onReceiveEvent:(data: advertising.AdvertisingStateChangeInfo) => void =
  (data: advertising.AdvertisingStateChangeInfo) => {
  console.info('advertisingId:' + data.advertisingId);
  console.info('advertisingState:' + data.state);
};
try {
  advertising.on('advertisingStateChange', onReceiveEvent);
} catch (err) {
  console.error('errCode: ' + (err as BusinessError).code + ', errMessage: ' + (err as BusinessError).message);
}
```

#### off( 'advertisingStateChange')

off(type: 'advertisingStateChange', callback?: Callback<AdvertisingStateChangeInfo>): void

Unsubscribes from the NearLink advertising status change event. This API uses an asynchronous callback to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.ACCESS_NEARLINK

**System capability:** SystemCapability.Communication.NearLink.Core

**Since:** 5.0.1(13)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event type. The value **'advertisingStateChange'** indicates an advertising status change event. |
| callback | Callback<[AdvertisingStateChangeInfo](#advertisingstatechangeinfo)> | No | Callback used to return the advertising status change information. If this parameter is set, the current callback subscription is canceled. If this parameter is not set, all callbacks corresponding to the type are unsubscribed. |

**Error codes:**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-nearlink).

| ID | Error Message |
| --- | --- |
| 201 | Permission verification failed. The application does not have the permission required to call the API. |
| 801 | Capability not supported. Possible causes: 1. The hardware does not support the capability; 2. The chip does not support the capability; 3. A dependent service feature is not supported. |

**Example:**

```
import { advertising } from '@kit.NearLinkKit';
import { BusinessError } from '@kit.BasicServicesKit';

try {
  advertising.off('advertisingStateChange');
} catch (err) {
  console.error('errCode: ' + (err as BusinessError).code + ', errMessage: ' + (err as BusinessError).message);
}
```

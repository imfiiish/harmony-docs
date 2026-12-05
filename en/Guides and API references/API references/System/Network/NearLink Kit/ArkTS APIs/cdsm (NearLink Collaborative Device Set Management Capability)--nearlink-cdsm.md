---
title: "cdsm (NearLink Collaborative Device Set Management Capability)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/nearlink-cdsm
fileName: nearlink-cdsm
lang: en
section: "Guides and API references > API references > System > Network > NearLink Kit > ArkTS APIs"
updated: "2026-12-02 12:01:50"
---
# cdsm (NearLink Collaborative Device Set Management Capability)

This module provides the capability of querying the NearLink collaborative device set information.

**Since:** 6.1.1(24)

#### Modules to Import

```
import { cdsm } from '@kit.NearLinkKit';
```

#### createCdsmClient

createCdsmClient(address: string): CdsmClient

Creates a cdsm client instance.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.ACCESS_NEARLINK

**System capability:** SystemCapability.Communication.NearLink.Core

**Since:** 6.1.1(24)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| address | string | Yes | Address of a member device in the set of paired and connected cooperative devices. The address format is 11:22:33:AA:BB:FF. The address must be in the criterion MAC address format, which consists of 17 characters (including colons). The format is xx:xx:xx:xx:xx:xx, where x is a hexadecimal number. |

**Returns:**

| Type | Description |
| --- | --- |
| [CdsmClient](#cdsmclient) | cdsm client instance. |

**Error codes:**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-nearlink).

| ID | Error Message |
| --- | --- |
| 201 | Permission verification failed. The application does not have the permission required to call the API. |
| 801 | Capability not supported. Possible causes: 1. The hardware does not support the capability; 2. The chip does not support the capability; 3. A dependent service feature is not supported. |
| 1009700003 | NearLink is off. |
| 1009700050 | Coordinated Devices Set Management not supported. |
| 1009700099 | Operation failed. |

**Example:**

```
import { cdsm } from '@kit.NearLinkKit';
import { BusinessError } from '@kit.BasicServicesKit';

let addr: string = '00:11:22:33:AA:FF'; // Address of a member device in the set of paired and connected cooperative devices.
let client: cdsm.CdsmClient;
try {
  client = cdsm.createCdsmClient(addr);
  console.info('client: ' + JSON.stringify(client));
} catch (err) {
  console.error('errCode: ' + (err as BusinessError).code + ', errMessage: ' + (err as BusinessError).message);
}
```

#### CdsmClient

This capability allows your app to obtain the cooperative device set information of a remote device. Before doing so, you must create a **CdsmClient** instance using the **cdsm.createCdsmClient** method.

You need to create only one instance for a remote device per app.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.Communication.NearLink.Core

**Since:** 6.1.1(24)

#### getCdsmInfo

getCdsmInfo(): CdsmInfo

Queries information about the cooperative device set of a remote device.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.ACCESS_NEARLINK

**System capability:** SystemCapability.Communication.NearLink.Core

**Since:** 6.1.1(24)

**Returns:**

| Type | Description |
| --- | --- |
| [CdsmInfo](#cdsminfo) | Information about the cooperative device set of a remote device. |

**Error codes:**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-nearlink).

| ID | Error Message |
| --- | --- |
| 201 | Permission verification failed. The application does not have the permission required to call the API. |
| 1009700003 | NearLink is off. |
| 1009700099 | Operation failed. |

**Example:**

```
import { cdsm } from '@kit.NearLinkKit';
import { BusinessError } from '@kit.BasicServicesKit';

let addr: string = '00:11:22:33:AA:FF'; // Address of a member device in the set of paired and connected cooperative devices.
let client: cdsm.CdsmClient;
try {
  client = cdsm.createCdsmClient(addr); // You need to create only one instance for a remote device per app.
  let cdsmInformation: cdsm.CdsmInfo = client.getCdsmInfo();
  console.info('cdsmInformation:' + JSON.stringify(cdsmInformation));
} catch (err) {
  console.error('errCode: ' + (err as BusinessError).code + ', errMessage: ' + (err as BusinessError).message);
}
```

#### onCdsmInfoChange

onCdsmInfoChange(callback: Callback<CdsmInfo>): void

Subscribes to the event of changes in the cooperative device set of a remote device. This API uses an asynchronous callback to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.ACCESS_NEARLINK

**System capability:** SystemCapability.Communication.NearLink.Core

**Since:** 6.1.1(24)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callback | Callback<[CdsmInfo](#cdsminfo)> | Yes | Callback used to return information about the cooperative device set of a remote device. |

**Error codes:**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-nearlink).

| ID | Error Message |
| --- | --- |
| 201 | Permission verification failed. The application does not have the permission required to call the API. |

**Example:**

```
import { cdsm } from '@kit.NearLinkKit';
import { BusinessError, Callback } from '@kit.BasicServicesKit';

let callback: Callback<cdsm.CdsmInfo> = (data: cdsm.CdsmInfo) => {
  console.info('CdsmInfo:' + JSON.stringify(data));
};

let addr: string = '00:11:22:33:AA:FF'; // Address of a member device in the set of paired and connected cooperative devices.
let client: cdsm.CdsmClient;
try {
  client = cdsm.createCdsmClient(addr); // You need to create only one instance for a remote device per app.
  client.onCdsmInfoChange(callback);
} catch (err) {
  console.error('errCode: ' + (err as BusinessError).code + ', errMessage: ' + (err as BusinessError).message);
}
```

#### offCdsmInfoChange

offCdsmInfoChange(callback?: Callback<CdsmInfo>): void

Unsubscribes from the event of changes in the cooperative device set of a remote device. This API uses an asynchronous callback to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.ACCESS_NEARLINK

**System capability:** SystemCapability.Communication.NearLink.Core

**Since:** 6.1.1(24)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callback | Callback<[CdsmInfo](#cdsminfo)> | No | Callback used to return information about the cooperative device set of a remote device. If this parameter is set, the current callback subscription is canceled. If this parameter is not specified, all callbacks corresponding to the event of changes in the cooperative device set of a remote device are canceled. |

**Error codes:**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-nearlink).

| ID | Error Message |
| --- | --- |
| 201 | Permission verification failed. The application does not have the permission required to call the API. |

**Example:**

```
import { cdsm } from '@kit.NearLinkKit';
import { BusinessError, Callback } from '@kit.BasicServicesKit';

let callback: Callback<cdsm.CdsmInfo> = (data: cdsm.CdsmInfo) => {
  console.info('CdsmInfo:' + JSON.stringify(data));
};

let addr: string = '00:11:22:33:AA:FF'; // Address of a member device in the set of paired and connected cooperative devices.
let client: cdsm.CdsmClient;
try {
  client = cdsm.createCdsmClient(addr); // You need to create only one instance for a remote device per app.
  client.onCdsmInfoChange(callback);
  client.offCdsmInfoChange(callback);
} catch (err) {
  console.error('errCode: ' + (err as BusinessError).code + ', errMessage: ' + (err as BusinessError).message);
}
```

#### CdsmInfo

Information about the cooperative device set.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.Communication.NearLink.Core

**Since:** 6.1.1(24)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| members | Array<[CdsmMemberInfo](#cdsmmemberinfo)> | No | No | Cooperative device set information. |

#### CdsmMemberInfo

Member information of the cooperative device set.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.Communication.NearLink.Core

**Since:** 6.1.1(24)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| address | string | No | No | Member device address. |
| state | [CdsmConnectionState](#cdsmconnectionstate) | No | No | Member device connection status. |

#### CdsmConnectionState

Enumerated values of connection statuses with a set of cooperative devices of a remote device.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.Communication.NearLink.Core

**Since:** 6.1.1(24)

| Name | Value | Description |
| --- | --- | --- |
| DISCONNECTED | 0 | Disconnected. |
| CONNECTED | 1 | Connected. |

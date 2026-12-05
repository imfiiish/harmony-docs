---
title: "gameNearbyTransfer (Nearby Transfer)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-nearbytransfer
fileName: gameservice-nearbytransfer
lang: en
section: "Guides and API references > API references > Application Services > Game Service Kit > ArkTS APIs"
updated: "2026-12-02 11:54:59"
---
# gameNearbyTransfer (Nearby Transfer)

This module provides the nearby transfer capability of Game Service Kit, including the transfer of game resource packages and installation packages. Games can use this capability to implement high-speed transfer and sharing of game resource packages and installation packages between devices.

**Model restriction:** APIs of this module can be used only in the stage model.

**Since:** 5.1.0(18)

#### Modules to Import

```
import { gameNearbyTransfer } from '@kit.GameServiceKit';
```

#### CreateParameters

Parameter creation class.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.GameService.GameNearby

**Since:** 5.1.0(18)

| **Name** | **Type** | Read-Only | Optional | **Description** |
| --- | --- | --- | --- | --- |
| moduleName | string | No | No | Module name. The value length range is [1, 1024]. |
| abilityName | string | No | No | Ability name. The value length range is [1, 1024]. |
| needShowSystemUI | boolean | No | Yes | Indicates whether to display the system UI. - **true**: yes - **false**: no The default value is **false**. |
| context | common.[UIAbilityContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext) | No | Yes | **UIAbility** context. This parameter is mandatory when **needShowSystemUI** is set to **true**. |
| mode | [Mode](#mode) | No | Yes | File package transfer mode. The default value is **1**, indicating the API mode. **Since:** 6.0.0(20) |
| contentType | [ContentType](#contenttype) | No | Yes | Content type. The default value is **RESOURCE_PACKAGE**. **Since:** 6.1.0(23) |
| gameLinking | string | No | Yes | Game link, that is, App Linking or Deep Linking. The game will be launched through **gameLinking** only when **contentType** is set to **INSTALLATION_PACKAGE** and the game has been installed on the receiver. For details, please refer to [Using App Linking for App-to-App Redirection](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/app-linking-startup) and [Using Deep Linking for Application Redirection](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/deep-linking-startup). The value length range is [0, 2048]. **Since:** 6.1.0(23) |

#### ConnectNotification

Connection notification class.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.GameService.GameNearby

**Since:** 5.1.0(18)

| **Name** | **Type** | Read-Only | Optional | **Description** |
| --- | --- | --- | --- | --- |
| connectState | [ConnectState](#connectstate) | No | No | Connection status. |
| message | string | No | Yes | Connection result message. |
| remoteDeviceName | string | No | Yes | Name of a remote device. |

#### BindParameters

Binding parameter class.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.GameService.GameNearby

**Since:** 6.0.0(20)

| **Name** | **Type** | Read-Only | Optional | **Description** |
| --- | --- | --- | --- | --- |
| deviceId | string | No | No | Device ID. The value length range is [1, 128]. |
| networkId | string | No | No | Device network ID. The value length range is [1, 128]. |

#### NearbyGameDevice

Nearby transfer device class.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.GameService.GameNearby

**Since:** 6.0.0(20)

| **Name** | **Type** | Read-Only | Optional | **Description** |
| --- | --- | --- | --- | --- |
| deviceName | string | No | No | Device name. |
| deviceId | string | No | No | Device ID. |
| networkId | string | No | No | Device network ID. |

#### DiscoveryResult

Discovery result class.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.GameService.GameNearby

**Since:** 6.0.0(20)

| **Name** | **Type** | Read-Only | Optional | **Description** |
| --- | --- | --- | --- | --- |
| nearbyGameDevices | Array<[NearbyGameDevice](#nearbygamedevice)> | No | No | List of discovered devices. |

#### CreateResult

Result creation class.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.GameService.GameNearby

**Since:** 5.1.0(18)

| **Name** | **Type** | Read-Only | Optional | **Description** |
| --- | --- | --- | --- | --- |
| localDeviceName | string | No | No | Name of the local device. |
| linkingForInstallation | string | No | Yes | Installation package transfer link. This parameter is returned only when the transfer type is installation package transfer. The value length range is [0, 2048]. **Since:** 6.1.0(23) |

#### TransferNotification

Transfer notification class.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.GameService.GameNearby

**Since:** 5.1.0(18)

| **Name** | **Type** | Read-Only | Optional | **Description** |
| --- | --- | --- | --- | --- |
| transferState | [TransferState](#transferstate) | No | No | Transfer status. |
| transferInfo | [TransferInfo](#transferinfo) | No | No | Transfer information. |
| fileStoragePath | string | No | Yes | Sandbox path of the directory for storing the files that have been received by the receiver. For details, please refer to [App Sandbox Directory](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/app-sandbox-directory). This parameter is returned after the transfer is complete. |

#### FileInfo

File information class.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.GameService.GameNearby

**Since:** 5.1.0(18)

| **Name** | **Type** | Read-Only | Optional | **Description** |
| --- | --- | --- | --- | --- |
| path | string | No | No | File path, where a sandbox path is used. For details, please refer to [App Sandbox Directory](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/app-sandbox-directory). The value length range is [1, 2048]. |
| hash | string | No | Yes | Hash value of a file. The value length range is [0, 256]. |

#### PackageInfo

Package information class.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.GameService.GameNearby

**Since:** 5.1.0(18)

| **Name** | **Type** | Read-Only | Optional | **Description** |
| --- | --- | --- | --- | --- |
| name | string | No | Yes | Name of the package. The value length range is [0, 2048]. |
| version | string | No | Yes | Version number, whose format can be defined by yourself. The value length range is [0, 256]. |
| files | Array<[FileInfo](#fileinfo)> | No | Yes | File list. The list can contain a maximum of 10,000 files. |
| extraData | string | No | Yes | Extended data. The value length range is [0, 2048]. |

#### PackageFile

Class of package files to be transferred.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.GameService.GameNearby

**Since:** 5.1.0(18)

| **Name** | **Type** | Read-Only | Optional | **Description** |
| --- | --- | --- | --- | --- |
| srcPath | string | No | No | Source file path, which is the app sandbox path of the sender. For details, please refer to [App Sandbox Directory](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/app-sandbox-directory). The value length range is [1, 2048]. Complete path. |
| destPath | string | No | No | Destination file path, which is the app sandbox path of the receiver. For details, please refer to [App Sandbox Directory](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/app-sandbox-directory). The value length range is [1, 2048]. Relative path. The complete path is [fileStoragePath](#transfernotification)+**destPath**. |

#### PackageData

Class of package data to be transferred.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.GameService.GameNearby

**Since:** 5.1.0(18)

| **Name** | **Type** | Read-Only | Optional | **Description** |
| --- | --- | --- | --- | --- |
| name | string | No | Yes | Name of the package. The value length range is [0, 2048]. |
| version | string | No | Yes | Version number. The value length range is [0, 256]. |
| files | Array<[PackageFile](#packagefile)> | No | No | List of files to be transferred. For versions earlier than 6.0.2(22), the maximum number of files in the list is 10,000. For 6.0.2(22), the maximum number of files is 200,000. For versions later than 6.0.2(22), the maximum number of files is 500,000. |

#### ReturnResult

Result class.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.GameService.GameNearby

**Since:** 5.1.0(18)

| **Name** | **Type** | Read-Only | Optional | **Description** |
| --- | --- | --- | --- | --- |
| code | number | No | No | Result code. For details, please refer to [NearbyTransferErrorCode](#nearbytransfererrorcode). |
| message | string | No | Yes | Result message. |

#### PackageInfoResult

Class of the package information comparison result.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.GameService.GameNearby

**Since:** 5.1.0(18)

| **Name** | **Type** | Read-Only | Optional | **Description** |
| --- | --- | --- | --- | --- |
| packageInfoResultCode | [PackageInfoResultCode](#packageinforesultcode) | No | No | Comparison result code. |
| message | string | No | Yes | Comparison result information. |

#### TransferInfo

Transfer information class.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.GameService.GameNearby

**Since:** 5.1.0(18)

| **Name** | **Type** | Read-Only | Optional | **Description** |
| --- | --- | --- | --- | --- |
| expectedTime | number | No | No | Remaining transfer time, in seconds. |
| transferredPackageSize | number | No | No | Transferred package size, in bytes. |
| totalPackageSize | number | No | No | Total package size, in bytes. |
| rate | number | No | No | Transmission rate, in byte/s. |

#### RemoteInstallationInfo

Installation information class.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.GameService.GameNearby

**Since:** 6.1.0(23)

| **Name** | **Type** | Read-Only | Optional | **Description** |
| --- | --- | --- | --- | --- |
| installed | boolean | No | No | Indicates whether the installation package has been installed on the receiver. - **true**: yes - **false**: no The default value is **false**. |

#### Mode

Enumerated objects of the file package transfer mode.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.GameService.GameNearby

**Since:** 6.0.0(20)

| **Name** | **Value** | **Description** |
| --- | --- | --- |
| API | 1 | API mode, which uses the nearby transfer API for file transfer. |
| KNOCK | 2 | Tap to Transfer mode. For details, please refer to [Tap to Transfer](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/knock-share-between-phones-overview). |
| GESTURES | 3 | Grab & drop mode. For details, please refer to [Grab & drop](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/gestures-share-overview). **Since:** 6.1.0(23) |

#### ConnectState

Enumeration of connection statuses.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.GameService.GameNearby

**Since:** 5.1.0(18)

| **Name** | **Value** | **Description** |
| --- | --- | --- |
| CONNECTED | 0 | Connected. |
| DISCONNECTED | 1 | Disconnected. |

#### TransferState

Enumeration of transfer statuses.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.GameService.GameNearby

**Since:** 5.1.0(18)

| **Name** | **Value** | **Description** |
| --- | --- | --- |
| SEND_START | 0 | About to send. |
| SEND_PROCESS | 1 | Sending. |
| SEND_FINISH | 2 | Sent. |
| SEND_ERROR | 3 | Sending error. |
| RECEIVE_START | 4 | About to receive. |
| RECEIVE_PROCESS | 5 | Receiving. |
| RECEIVE_FINISH | 6 | Received. |
| RECEIVE_ERROR | 7 | Receiving error. |

#### PackageInfoResultCode

Enumeration of result codes for package information comparison.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.GameService.GameNearby

**Since:** 5.1.0(18)

| **Name** | Value | **Description** |
| --- | --- | --- |
| ERROR | -1 | Comparison error. |
| PACKAGE_AVAILABLE_COMPARED | 0 | Available after comparison. |
| PACKAGE_UNAVAILABLE_COMPARED | 1 | Unavailable after comparison. |

#### ContentType

Enumeration of transferred content types.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.GameService.GameNearby

**Since:** 6.1.0(23)

| **Name** | Value | **Description** |
| --- | --- | --- |
| RESOURCE_PACKAGE | 1 | Resource package, which is used to transmit in-game resources (such as game maps) if the game has been installed on the receiver. |
| INSTALLATION_PACKAGE | 2 | Installation package, which is transferred if the game has not been installed on the receiver. |

#### NearbyTransferErrorCode

Error code class.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.GameService.GameNearby

**Since:** 5.1.0(18)

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-gameservice).

| **Name** | Value | **Description** |
| --- | --- | --- |
| INTERNAL_ERROR | 1018300001 | Common internal error. |
| AUTH_FAILED | 1018300002 | Authentication failure. |
| INVALID_REQUEST | 1018300003 | Invalid request. |
| NO_SERVICE_AVAILABLE | 1018300004 | Service unavailable. |
| WLAN_BLUETOOTH_MUST_BE_ON | 1018300005 | WLAN and Bluetooth must be enabled at the same time. |
| PUBLISH_FAILED | 1018300006 | Publishing failed. |
| DISCOVERY_FAILED | 1018300007 | Discovery failed. |
| INVALID_PARAMETER | 1018300008 | Invalid parameter. **Since:** 6.0.0(20) |

#### gameNearbyTransfer.on('connectNotify')

on(type: 'connectNotify', callback: Callback<ConnectNotification>): void

Subscribes to the connection notification event. This API uses an asynchronous callback to return the result.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.GameService.GameNearby

**Since:** 5.1.0(18)

**Parameters:**

| **Parameter** | **Type** | **Mandatory** | **Description** |
| --- | --- | --- | --- |
| type | string | Yes | Type of the event to listen for. The **connectNotify** event is supported and will be triggered after a link is connected. |
| callback | Callback<[ConnectNotification](#connectnotification)> | Yes | Callback used to return the connection notification object. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 401 | Parameter error. Possible causes: 3. Parameter verification failed. |

**Example:**

```
import { hilog } from '@kit.PerformanceAnalysisKit';
import { gameNearbyTransfer } from '@kit.GameServiceKit';
import { BusinessError } from '@kit.BasicServicesKit';

try {
  // Subscribe to the connection notification event.
  gameNearbyTransfer.on('connectNotify', connectNotifyCallBack);
} catch (error) {
  // The subscription to the connection notification event fails.
  let err = error as BusinessError;
  hilog.error(0x0000, 'nearby', `Failed to subscribe connectNotify. Code: ${err.code}, message: ${err.message}`);
}

function connectNotifyCallBack(callback: gameNearbyTransfer.ConnectNotification) {
  // Obtain the connection status.
  hilog.info(0x0000, 'nearby', `connectNotify. State: ${callback.connectState}`);
}
```

#### gameNearbyTransfer.off('connectNotify')

off(type: 'connectNotify', callback?: Callback<ConnectNotification>): void

Unsubscribes from the connection notification event. This API uses an asynchronous callback to return the result.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.GameService.GameNearby

**Since:** 5.1.0(18)

**Parameters:**

| **Parameter** | **Type** | **Mandatory** | **Description** |
| --- | --- | --- | --- |
| type | string | Yes | Type of the event to listen for. The **connectNotify** event is supported and will be triggered after a link is connected. |
| callback | Callback<[ConnectNotification](#connectnotification)> | No | Callback used to return the connection notification object. If this parameter is specified, the corresponding callback subscription will be canceled. If this parameter is empty, all callback subscriptions for the **connectNotify** event will be canceled. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 401 | Parameter error. Possible causes: 3. Parameter verification failed. |

**Example:**

```
import { hilog } from '@kit.PerformanceAnalysisKit';
import { gameNearbyTransfer } from '@kit.GameServiceKit';
import { BusinessError } from '@kit.BasicServicesKit';

try {
  // Unsubscribe from the connection notification event.
  gameNearbyTransfer.off('connectNotify', connectNotifyCallBack);
} catch (error) {
  // Unsubscription failed.
  let err = error as BusinessError;
  hilog.error(0x0000, 'nearby', `Failed to unsubscribe connectNotify. Code: ${err.code}, message: ${err.message}`);
}

function connectNotifyCallBack(callback: gameNearbyTransfer.ConnectNotification) {
  // Obtain the connection status.
  hilog.info(0x0000, 'nearby', `connectNotify. State: ${callback.connectState}`);
}
```

#### gameNearbyTransfer.on('discovery')

on(type: 'discovery', callback: Callback<DiscoveryResult>): void

Subscribes to the discovery result event. This API uses an asynchronous callback to return the result.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.GameService.GameNearby

**Since:** 6.0.0(20)

**Parameters:**

| **Parameter** | **Type** | **Mandatory** | **Description** |
| --- | --- | --- | --- |
| type | string | Yes | Type of the event to listen for. The supported event is **discovery**, which is triggered after a device is discovered. |
| callback | Callback<[DiscoveryResult](#discoveryresult)> | Yes | Callback used to return the discovery result. |

**Error codes:**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-gameservice).

| ID | Error Message |
| --- | --- |
| 1018300008 | Invalid parameter. |

**Example:**

```
import { hilog } from '@kit.PerformanceAnalysisKit';
import { gameNearbyTransfer } from '@kit.GameServiceKit';
import { BusinessError } from '@kit.BasicServicesKit';

try {
  // Subscribe to the discovery result.
  gameNearbyTransfer.on('discovery', discoveryCallBack);
} catch (error) {
  // Subscription failed.
  let err = error as BusinessError;
  hilog.error(0x0000, 'nearby', `Failed to subscribe discovery. Code: ${err.code}, message: ${err.message}`);
}

function discoveryCallBack(callback: gameNearbyTransfer.DiscoveryResult) {
  // Obtain the discovered devices and display the device list.
  callback.nearbyGameDevices.forEach((device: gameNearbyTransfer.NearbyGameDevice, index: number) => {
    hilog.info(0x0000, 'nearby', `device info. name: ${device.deviceName}, index: ${index}`);
    // You can add the logic for displaying the device list here.
  });
}
```

#### gameNearbyTransfer.off('discovery')

off(type: 'discovery', callback?: Callback<DiscoveryResult>): void

Unsubscribes from the discovery result event. This API uses an asynchronous callback to return the result.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.GameService.GameNearby

**Since:** 6.0.0(20)

**Parameters:**

| **Parameter** | **Type** | **Mandatory** | **Description** |
| --- | --- | --- | --- |
| type | string | Yes | Type of the event to listen for. The supported event is **discovery**, which is triggered after a device is discovered. |
| callback | Callback<[DiscoveryResult](#discoveryresult)> | No | Callback used to return the discovery result. If this parameter is specified, the corresponding callback subscription will be canceled. If this parameter is empty, all callback subscriptions for the **discovery** event will be canceled. |

**Error codes:**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-gameservice).

| ID | Error Message |
| --- | --- |
| 1018300008 | Invalid parameter. |

**Example:**

```
import { hilog } from '@kit.PerformanceAnalysisKit';
import { gameNearbyTransfer } from '@kit.GameServiceKit';
import { BusinessError } from '@kit.BasicServicesKit';

try {
  // Cancel the subscription.
  gameNearbyTransfer.off('discovery', discoveryCallBack);
} catch (error) {
  // Unsubscription failed.
  let err = error as BusinessError;
  hilog.error(0x0000, 'nearby', `Failed to unsubscribe discovery. Code: ${err.code}, message: ${err.message}`);
}

function discoveryCallBack(callback: gameNearbyTransfer.DiscoveryResult) {
  // Obtain the discovered devices and display the device list.
  callback.nearbyGameDevices.forEach((device: gameNearbyTransfer.NearbyGameDevice, index: number) => {
    hilog.info(0x0000, 'nearby', `device info. name: ${device.deviceName}, index: ${index}`);
    // You can add the logic for displaying the device list here.
  });
}
```

#### gameNearbyTransfer.on('receivePackageInfo')

on(type: 'receivePackageInfo', callback: Callback<PackageInfo>): void

Subscribes to the package information receiving event. This API uses an asynchronous callback to return the result.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.GameService.GameNearby

**Since:** 5.1.0(18)

**Parameters:**

| **Parameter** | **Type** | **Mandatory** | **Description** |
| --- | --- | --- | --- |
| type | string | Yes | Type of the event to listen for. The **receivePackageInfo** event is supported and will be triggered after the file information sent by the receiver is received. |
| callback | Callback<[PackageInfo](#packageinfo)> | Yes | Callback used to return the package information object. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 401 | Parameter error. Possible causes: 3. Parameter verification failed. |

**Example:**

```
import { hilog } from '@kit.PerformanceAnalysisKit';
import { gameNearbyTransfer } from '@kit.GameServiceKit';
import { BusinessError } from '@kit.BasicServicesKit';

try {
  // Subscribe to the package information receiving event.
  gameNearbyTransfer.on('receivePackageInfo', receivePackageInfoCallBack);
} catch (error) {
  // The subscription to the package information receiving event fails.
  let err = error as BusinessError;
  hilog.error(0x0000, 'nearby', `Failed to subscribe receivePackageInfo. Code: ${err.code}, message: ${err.message}`);
}
function receivePackageInfoCallBack(callback: gameNearbyTransfer.PackageInfo) {
  // Obtain the receiver's package information and version number.
  hilog.info(0x0000, 'nearby', `get package info. version: ${callback.version}`);
}
```

#### gameNearbyTransfer.off('receivePackageInfo')

off(type: 'receivePackageInfo', callback?: Callback<PackageInfo>): void

Unsubscribes from the package information receiving event. This API uses an asynchronous callback to return the result.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.GameService.GameNearby

**Since:** 5.1.0(18)

**Parameters:**

| **Parameter** | **Type** | **Mandatory** | **Description** |
| --- | --- | --- | --- |
| type | string | Yes | Type of the event to listen for. The **receivePackageInfo** event is supported and will be triggered after the file information sent by the receiver is received. |
| callback | Callback<[PackageInfo](#packageinfo)> | No | Callback used to return the package information object. If this parameter is specified, the corresponding callback subscription will be canceled. If this parameter is empty, all callback subscriptions for the **receivePackageInfo** event will be canceled. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 401 | Parameter error. Possible causes: 3. Parameter verification failed. |

**Example:**

```
import { hilog } from '@kit.PerformanceAnalysisKit';
import { gameNearbyTransfer } from '@kit.GameServiceKit';
import { BusinessError } from '@kit.BasicServicesKit';

try {
  // Unsubscribe from the package information receiving event.
  gameNearbyTransfer.off('receivePackageInfo', receivePackageInfoCallBack);
} catch (error) {
  // Unsubscription failed.
  let err = error as BusinessError;
  hilog.error(0x0000, 'nearby', `Failed to unsubscribe receivePackageInfo. Code: ${err.code}, message: ${err.message}`);
}

function receivePackageInfoCallBack(callback: gameNearbyTransfer.PackageInfo) {
  // Obtain the receiver's package information and version number.
  hilog.info(0x0000, 'nearby', `get package info. version: ${callback.version}`);
}
```

#### gameNearbyTransfer.on('transferNotify')

on(type: 'transferNotify', callback: Callback<TransferNotification>): void

Subscribes to the transfer notification event. This API uses an asynchronous callback to return the result.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.GameService.GameNearby

**Since:** 5.1.0(18)

**Parameters:**

| **Parameter** | **Type** | **Mandatory** | **Description** |
| --- | --- | --- | --- |
| type | string | Yes | Type of the event to listen for. The **transferNotify** event is supported and will be triggered during file transfer. |
| callback | Callback<[TransferNotification](#transfernotification)> | Yes | Callback used to return the transfer notification object. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 401 | Parameter error. Possible causes: 3. Parameter verification failed. |

**Example:**

```
import { hilog } from '@kit.PerformanceAnalysisKit';
import { gameNearbyTransfer } from '@kit.GameServiceKit';
import { BusinessError } from '@kit.BasicServicesKit';

try {
  // Subscribe to the transfer notification event.
  gameNearbyTransfer.on('transferNotify', transferNotifyCallBack);
} catch (error) {
  // The subscription to the transfer notification event fails.
  let err = error as BusinessError;
  hilog.error(0x0000, 'nearby', `Failed to subscribe transferNotify. Code: ${err.code}, message: ${err.message}`);
}

function transferNotifyCallBack(callback: gameNearbyTransfer.TransferNotification) {
  // Obtain the transfer status.
  hilog.info(0x0000, 'nearby', `transferNotify. transferState: ${callback.transferState}`);
}
```

#### gameNearbyTransfer.off('transferNotify')

off(type: 'transferNotify', callback?: Callback<TransferNotification>): void

Unsubscribes from the transfer notification event. This API uses an asynchronous callback to return the result.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.GameService.GameNearby

**Since:** 5.1.0(18)

**Parameters:**

| **Parameter** | **Type** | **Mandatory** | **Description** |
| --- | --- | --- | --- |
| type | string | Yes | Type of the event to listen for. The **transferNotify** event is supported and will be triggered during file transfer. |
| callback | Callback<[TransferNotification](#transfernotification)> | No | Callback used to return the transfer notification object. If this parameter is specified, the corresponding callback subscription will be canceled. If this parameter is empty, all callback subscriptions for the **transferNotify** event will be canceled. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 401 | Parameter error. Possible causes: 3. Parameter verification failed. |

**Example:**

```
import { hilog } from '@kit.PerformanceAnalysisKit';
import { gameNearbyTransfer } from '@kit.GameServiceKit';
import { BusinessError } from '@kit.BasicServicesKit';

try {
  // Unsubscribe from the transfer notification event.
  gameNearbyTransfer.off('transferNotify', transferNotifyCallBack);
} catch (error) {
  // Unsubscription failed.
  let err = error as BusinessError;
  hilog.error(0x0000, 'nearby', `Failed to unsubscribe transferNotify. Code: ${err.code}, message: ${err.message}`);
}

function transferNotifyCallBack(callback: gameNearbyTransfer.TransferNotification) {
  // Obtain the transfer status.
  hilog.info(0x0000, 'nearby', `transferNotify. transferState: ${callback.transferState}`);
}
```

#### gameNearbyTransfer.on('error')

on(type: 'error', callback: Callback<ReturnResult>): void

Subscribes to the error event. This API uses an asynchronous callback to return the result.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.GameService.GameNearby

**Since:** 5.1.0(18)

**Parameters:**

| **Parameter** | **Type** | **Mandatory** | **Description** |
| --- | --- | --- | --- |
| type | string | Yes | Type of the event to listen for. The **error** event is supported and will be triggered when an internal error occurs. |
| callback | Callback<[ReturnResult](#returnresult)> | Yes | Callback used to return the result information object. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 401 | Parameter error. Possible causes: 3. Parameter verification failed. |

**Example:**

```
import { hilog } from '@kit.PerformanceAnalysisKit';
import { gameNearbyTransfer } from '@kit.GameServiceKit';
import { BusinessError } from '@kit.BasicServicesKit';

try {
  // Subscribe to the error event.
  gameNearbyTransfer.on('error', errorCallBack);
} catch (error) {
  // The subscription to the error event fails.
  let err = error as BusinessError;
  hilog.error(0x0000, 'nearby', `Failed to subscribe error. Code: ${err.code}, message: ${err.message}`);
}

function errorCallBack(callback: gameNearbyTransfer.ReturnResult) {
  hilog.error(0x0000, 'nearby', `Error info. Code: ${callback.code}, message: ${callback.message}`);
}
```

#### gameNearbyTransfer.off('error')

off(type: 'error', callback?: Callback<ReturnResult>): void

Unsubscribes from the error event. This API uses an asynchronous callback to return the result.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.GameService.GameNearby

**Since:** 5.1.0(18)

**Parameters:**

| **Parameter** | **Type** | **Mandatory** | **Description** |
| --- | --- | --- | --- |
| type | string | Yes | Type of the event to listen for. The **error** event is supported. |
| callback | Callback<[ReturnResult](#returnresult)> | No | Callback used to return the result information object. If this parameter is specified, the corresponding callback subscription will be canceled. If this parameter is empty, all callback subscriptions for the **error** event will be canceled. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 401 | Parameter error. Possible causes: 3. Parameter verification failed. |

**Example:**

```
import { hilog } from '@kit.PerformanceAnalysisKit';
import { gameNearbyTransfer } from '@kit.GameServiceKit';
import { BusinessError } from '@kit.BasicServicesKit';

try {
  // Unsubscribe from the error event.
  gameNearbyTransfer.off('error', errorCallBack);
} catch (error) {
  // Unsubscription failed.
  let err = error as BusinessError;
  hilog.error(0x0000, 'nearby', `Failed to unsubscribe errorCallBack. Code: ${err.code}, message: ${err.message}`);
}

function errorCallBack(callback: gameNearbyTransfer.ReturnResult) {
  hilog.error(0x0000, 'nearby', `Error info. Code: ${callback.code}, message: ${callback.message}`);
}
```

#### gameNearbyTransfer.onRemoteInstallationInfoNotify

onRemoteInstallationInfoNotify(callback: Callback<RemoteInstallationInfo>): void

Subscribes to the event of remote installation package information notifications during nearby transfer. This API uses an asynchronous callback to return the result.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.GameService.GameNearby

**Since:** 6.1.0(23)

**Parameters:**

| **Parameter** | **Type** | **Mandatory** | **Description** |
| --- | --- | --- | --- |
| callback | Callback<[RemoteInstallationInfo](#remoteinstallationinfo)> | Yes | Callback used to return the remote installation package information object. |

**Error codes:**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-gameservice).

| ID | Error Message |
| --- | --- |
| 1018300008 | Invalid parameter. |

**Example:**

```
import { hilog } from '@kit.PerformanceAnalysisKit';
import { gameNearbyTransfer } from '@kit.GameServiceKit';
import { BusinessError } from '@kit.BasicServicesKit';

try {
  gameNearbyTransfer.onRemoteInstallationInfoNotify(remoteCallBack);
} catch (error) {
  let err = error as BusinessError;
  hilog.error(0x0000, 'nearby', `Failed to subscribe onRemoteInstallationInfoNotify error. Code: ${err.code}, message: ${err.message}`);
}

function remoteCallBack(callback: gameNearbyTransfer.RemoteInstallationInfo) {
  // Whether the game has been installed on the receiver.
  hilog.info(0x0000, 'nearby', `remoteInstallationInfoNotify ${callback.installed}`);
}
```

#### gameNearbyTransfer.offRemoteInstallationInfoNotify

offRemoteInstallationInfoNotify(callback?: Callback<RemoteInstallationInfo>): void

Unsubscribes from the event of remote installation package information notifications during nearby transfer. This API uses an asynchronous callback to return the result.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.GameService.GameNearby

**Since:** 6.1.0(23)

**Parameters:**

| **Parameter** | **Type** | **Mandatory** | **Description** |
| --- | --- | --- | --- |
| callback | Callback<[RemoteInstallationInfo](#remoteinstallationinfo)> | No | Callback used to return the remote installation package information object. If this parameter is specified, the corresponding callback subscription will be canceled. If this parameter is empty, all callback subscriptions for the **onRemoteInstallationInfoNotify** event will be canceled. |

**Error codes:**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-gameservice).

| ID | Error Message |
| --- | --- |
| 1018300008 | Invalid parameter. |

**Example:**

```
import { hilog } from '@kit.PerformanceAnalysisKit';
import { gameNearbyTransfer } from '@kit.GameServiceKit';
import { BusinessError } from '@kit.BasicServicesKit';

try {
  gameNearbyTransfer.offRemoteInstallationInfoNotify(remoteCallBack);
} catch (error) {
  let err = error as BusinessError;
  hilog.error(0x0000, 'nearby', `Failed to unsubscribe offRemoteInstallationInfoNotify error. Code: ${err.code}, message: ${err.message}`);
}

function remoteCallBack(callback: gameNearbyTransfer.RemoteInstallationInfo) {
  // Whether the game has been installed on the receiver.
  hilog.info(0x0000, 'nearby', `remoteInstallationInfoNotify ${callback.installed}`);
}
```

#### gameNearbyTransfer.create

create(createParameters: CreateParameters): Promise<CreateResult>

Creates a nearby transfer service for the game. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.GameService.GameNearby

**Since:** 5.1.0(18)

**Parameters:**

| **Parameter** | **Type** | **Mandatory** | **Description** |
| --- | --- | --- | --- |
| createParameters | [CreateParameters](#createparameters) | Yes | Parameters for creating the service. |

**Returns:**

| Type | Description |
| --- | --- |
| Promise<[CreateResult](#createresult)> | Promise used to return the creation result. |

**Error codes:**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-gameservice) and [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 401 | Parameter error. Possible causes: 3. Parameter verification failed. |
| 1018300001 | System internal error. |
| 1018300002 | Authentication failed. |

**Example:**

Resource package transfer example:

```
import { common } from '@kit.AbilityKit';
import { hilog } from '@kit.PerformanceAnalysisKit';
import { gameNearbyTransfer } from '@kit.GameServiceKit';
import { BusinessError } from '@kit.BasicServicesKit';

@Component
struct Create {
  create() {
    let context = this.getUIContext()?.getHostContext() as common.UIAbilityContext;
    let initParam: gameNearbyTransfer.CreateParameters = {
      abilityName: context.abilityInfo.name,
      context: context,
      moduleName: context.abilityInfo.moduleName,
      needShowSystemUI: false // Whether to display the system UI.
    };

    try {
      gameNearbyTransfer.create(initParam).then((createResult) => {
        hilog.info(0x0000, 'nearby', `create success localDeviceName ${createResult.localDeviceName}`);
      }).catch((err: BusinessError) => {
        hilog.error(0x0000, 'nearby', `create failed. Code: ${err.code}, message: ${err.message}`);
      });
    } catch (error) {
      let err = error as BusinessError;
      hilog.error(0x0000, 'nearby', `create exception. Code: ${err.code}, message: ${err.message}`);
    }
  }

  build() {
    Row() {
      Button('create')
        .onClick(() => {
          this.create();
        })
        .width('100%')
    }
    .margin(16)
    .height('100%')
    .justifyContent(FlexAlign.Center)
  }
}
```

Installation package transfer example:

```
import { common } from '@kit.AbilityKit';
import { hilog } from '@kit.PerformanceAnalysisKit';
import { gameNearbyTransfer } from '@kit.GameServiceKit';
import { BusinessError } from '@kit.BasicServicesKit';

@Component
struct Create {
  async create() {
    // Create an installation package transfer task.
    let uiAbilityContext = this.getUIContext()?.getHostContext() as common.UIAbilityContext;
    let initParam: gameNearbyTransfer.CreateParameters = {
      abilityName: uiAbilityContext.abilityInfo.name,
      moduleName: uiAbilityContext.abilityInfo.moduleName,
      contentType: gameNearbyTransfer.ContentType.INSTALLATION_PACKAGE, // Specify the transfer content type as installation package.
      gameLinking: 'nearbytransfer://com.huawei.nearbytransferdemo?type=nearbyTransfer' // Specify the game link (Deep Link) for installation package transfer.
    };

    try {
      let createResult = await gameNearbyTransfer.create(initParam);
      hilog.info(0x0000, '[nearby]', `create success linking: ${createResult.linkingForInstallation}`);
    } catch (error) {
      let err = error as BusinessError;
      hilog.error(0x0000, 'nearby', `create failed. Code: ${err.code}, message: ${err.message}`);
    }
  }

  build() {
    Row() {
      Button('create')
        .onClick(() => {
          this.create();
        })
        .width('100%')
    }
    .margin(16)
    .height('100%')
    .justifyContent(FlexAlign.Center)
  }
}
```

#### gameNearbyTransfer.publishNearbyGame

publishNearbyGame(): Promise<void>

Publishes the nearby transfer service. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.GameService.GameNearby

**Since:** 5.1.0(18)

**Returns:**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes:**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-gameservice).

| ID | Error Message |
| --- | --- |
| 1018300001 | System internal error. |
| 1018300003 | Invalid request. |
| 1018300005 | The wireless network and Bluetooth should be enabled at the same time. |
| 1018300006 | Publishing failed. |

**Example:**

```
import { hilog } from '@kit.PerformanceAnalysisKit';
import { gameNearbyTransfer } from '@kit.GameServiceKit';
import { BusinessError } from '@kit.BasicServicesKit';

try {
  gameNearbyTransfer.publishNearbyGame().then(() => {
    hilog.info(0x0000, 'nearby', `publishNearbyGame success`);
  }).catch((err: BusinessError) => {
    hilog.error(0x0000, 'nearby', `publishNearbyGame failed. Code: ${err.code}, message: ${err.message}`);
  });
} catch (error) {
  let err = error as BusinessError;
  hilog.error(0x0000, 'nearby', `publishNearbyGame exception. Code: ${err.code}, message: ${err.message}`);
}
```

#### gameNearbyTransfer.discoveryNearbyGame

discoveryNearbyGame(): Promise<void>

Discovers nearby devices (performed by the sender). This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.GameService.GameNearby

**Since:** 6.0.0(20)

**Returns:**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes:**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-gameservice).

| ID | Error Message |
| --- | --- |
| 1018300001 | System internal error. |
| 1018300003 | Invalid request. |
| 1018300005 | The wireless network and Bluetooth should be enabled at the same time. |
| 1018300007 | Discovery failed. |

**Example:**

```
import { hilog } from '@kit.PerformanceAnalysisKit';
import { gameNearbyTransfer } from '@kit.GameServiceKit';
import { BusinessError } from '@kit.BasicServicesKit';

try {
  gameNearbyTransfer.discoveryNearbyGame().then(() => {
    hilog.info(0x0000, 'nearby', `discoveryNearbyGame success.`);
  }).catch((err: BusinessError) => {
    hilog.error(0x0000, 'nearby', `discoveryNearbyGame failed. Code: ${err.code}, message: ${err.message}`);
  });
} catch (error) {
  let err = error as BusinessError;
  hilog.error(0x0000, 'nearby', `discoveryNearbyGame exception. Code: ${err.code}, message: ${err.message}`);
}
```

#### gameNearbyTransfer.bindNearbyGame

bindNearbyGame(bindParameters: BindParameters): Promise<void>

Binds to the specified nearby transfer service (performed by the sender). This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.DISTRIBUTED_DATASYNC

**System capability:** SystemCapability.GameService.GameNearby

**Since:** 6.0.0(20)

**Parameters:**

| **Parameter** | **Type** | **Mandatory** | **Description** |
| --- | --- | --- | --- |
| bindParameters | [BindParameters](#bindparameters) | Yes | Binding parameter. |

**Returns:**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes:**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-gameservice) and [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 201 | Permission denied. |
| 1018300001 | System internal error. |
| 1018300003 | Invalid request. |
| 1018300005 | The wireless network and Bluetooth should be enabled at the same time. |
| 1018300008 | Invalid parameter. |

**Example:**

```
import { hilog } from '@kit.PerformanceAnalysisKit';
import { gameNearbyTransfer } from '@kit.GameServiceKit';
import { BusinessError } from '@kit.BasicServicesKit';

let bindInfo: gameNearbyTransfer.BindParameters = {
  deviceId: 'deviceId',
  networkId: 'networkId'
};
try {
  gameNearbyTransfer.bindNearbyGame(bindInfo).then(() => {
    hilog.info(0x0000, 'nearby', `bindNearbyGame success`);
  }).catch((err: BusinessError) => {
    hilog.error(0x0000, 'nearby', `bindNearbyGame failed. Code: ${err.code}, message: ${err.message}`);
  });
} catch (error) {
  let err = error as BusinessError;
  hilog.error(0x0000, 'nearby', `bindNearbyGame exception. Code: ${err.code}, message: ${err.message}`);
}
```

#### gameNearbyTransfer.autoBindNearbyGame

autoBindNearbyGame(): Promise<void>

Automatically binds to the nearby transfer service. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.DISTRIBUTED_DATASYNC

**System capability:** SystemCapability.GameService.GameNearby

**Since:** 5.1.0(18)

**Returns:**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes:**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-gameservice) and [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 201 | Permission denied. |
| 1018300001 | System internal error. |
| 1018300003 | Invalid request. |
| 1018300007 | Discovery failed. |

**Example:**

```
import { hilog } from '@kit.PerformanceAnalysisKit';
import { gameNearbyTransfer } from '@kit.GameServiceKit';
import { BusinessError } from '@kit.BasicServicesKit';

try {
  // Automatically bind to the nearby transfer service.
  gameNearbyTransfer.autoBindNearbyGame().then(() => {
    hilog.info(0x0000, 'nearby', `autoBindNearbyGame success`);
  }).catch((err: BusinessError) => {
    hilog.error(0x0000, 'nearby', `autoBindNearbyGame failed. Code: ${err.code}, message: ${err.message}`);
  });
} catch (error) {
  let err = error as BusinessError;
  hilog.error(0x0000, 'nearby', `autoBindNearbyGame exception. Code: ${err.code}, message: ${err.message}`);
}
```

#### gameNearbyTransfer.acceptCollaboration

acceptCollaboration(acceptParameters: Record<string, object>): Promise<void>

Accepts the collaboration. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.DISTRIBUTED_DATASYNC

**System capability:** SystemCapability.GameService.GameNearby

**Since:** 5.1.0(18)

**Parameters:**

| **Parameter** | **Type** | **Mandatory** | **Description** |
| --- | --- | --- | --- |
| acceptParameters | Record<string, object> | Yes | Parameters for collaboration acceptance. The number of records can range from 1 to 1024. |

**Returns:**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes:**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-gameservice) and [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 201 | Permission denied. |
| 401 | Parameter error. Possible causes: 3. Parameter verification failed. |
| 1018300001 | System internal error. |
| 1018300003 | Invalid request. |

**Example:**

```
import { gameNearbyTransfer } from '@kit.GameServiceKit';
import { AbilityConstant, UIAbility } from '@kit.AbilityKit';
import { hilog } from '@kit.PerformanceAnalysisKit';

export default class EntryAbility extends UIAbility {
  // Collaboration callback.
  onCollaborate(wantParam: Record<string, Object>): AbilityConstant.CollaborateResult {
    try {
      // Accept the collaboration request.
      gameNearbyTransfer.acceptCollaboration(wantParam).catch((err: BusinessError) => {
        hilog.error(0x0000, 'nearby', `acceptCollaboration failed. Code: ${err.code}, message: ${err.message}`);
      });
    } catch (error) {
      let err = error as BusinessError;
      hilog.error(0x0000, 'nearby', `acceptCollaboration exception. Code: ${err.code}, message: ${err.message}`);
    }
    return AbilityConstant.CollaborateResult.ACCEPT;
  }
}
```

#### gameNearbyTransfer.sendPackageInfo

sendPackageInfo(packageInfo: PackageInfo): Promise<void>

Sends the receiver's own file information (performed by the receiver). This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.DISTRIBUTED_DATASYNC

**System capability:** SystemCapability.GameService.GameNearby

**Since:** 5.1.0(18)

**Parameters:**

| **Parameter** | **Type** | **Mandatory** | **Description** |
| --- | --- | --- | --- |
| packageInfo | [PackageInfo](#packageinfo) | Yes | Package information. |

**Returns:**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes:**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-gameservice) and [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 201 | Permission denied. |
| 401 | Parameter error. Possible causes: 3. Parameter verification failed. |
| 1018300001 | System internal error. |
| 1018300003 | Invalid request. |

**Example:**

```
import { hilog } from '@kit.PerformanceAnalysisKit';
import { gameNearbyTransfer } from '@kit.GameServiceKit';
import { BusinessError } from '@kit.BasicServicesKit';

let packageInfo: gameNearbyTransfer.PackageInfo = {
  name: 'xxxx',
  files: [],
  version: '1.1.0', // App version.
  extraData: 'extraData' // Custom information.
};
let fileInfo: gameNearbyTransfer.FileInfo = {
  path: '/xxx/xxxx/files/data.zip',
  hash: 'fileHash' // Optional.
};
packageInfo.files?.push(fileInfo);
try {
  gameNearbyTransfer.sendPackageInfo(packageInfo).then(() => {
    hilog.info(0x0000, 'nearby', `sendPackageInfo success`);
  }).catch((err: BusinessError) => {
    hilog.error(0x0000, 'nearby', `sendPackageInfo failed. Code: ${err.code}, message: ${err.message}`);
  });
} catch (error) {
  let err = error as BusinessError;
  hilog.error(0x0000, 'nearby', `sendPackageInfo exception. Code: ${err.code}, message: ${err.message}`);
}
```

#### gameNearbyTransfer.replyPackageInfoResult

replyPackageInfoResult(packageInfoResult: PackageInfoResult): Promise<void>

Reports the package information comparison result to the nearby transfer service (performed by the sender). This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.DISTRIBUTED_DATASYNC

**System capability:** SystemCapability.GameService.GameNearby

**Since:** 5.1.0(18)

**Parameters:**

| **Parameter** | **Type** | **Mandatory** | **Description** |
| --- | --- | --- | --- |
| packageInfoResult | [PackageInfoResult](#packageinforesult) | Yes | Package information comparison result. |

**Returns:**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes:**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-gameservice) and [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 201 | Permission denied. |
| 401 | Parameter error. Possible causes: 3. Parameter verification failed. |
| 1018300001 | System internal error. |
| 1018300003 | Invalid request. |

**Example:**

```
import { hilog } from '@kit.PerformanceAnalysisKit';
import { gameNearbyTransfer } from '@kit.GameServiceKit';
import { BusinessError } from '@kit.BasicServicesKit';

let packageInfoResult: gameNearbyTransfer.PackageInfoResult = {
  packageInfoResultCode: gameNearbyTransfer.PackageInfoResultCode.PACKAGE_AVAILABLE_COMPARED
};
try {
  // Report the package information comparison result.
  gameNearbyTransfer.replyPackageInfoResult(packageInfoResult).then(() => {
    hilog.info(0x0000, 'nearby', `replyPackageInfoResult success`);
  }).catch((err: BusinessError) => {
    hilog.error(0x0000, 'nearby', `replyPackageInfoResult failed. Code: ${err.code}, message: ${err.message}`);
  });
} catch (error) {
  let err = error as BusinessError;
  hilog.error(0x0000, 'nearby', `replyPackageInfoResult exception. Code: ${err.code}, message: ${err.message}`);
}
```

#### gameNearbyTransfer.transferPackageData

transferPackageData(packageData: PackageData): Promise<void>

Starts to transfer package data. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.DISTRIBUTED_DATASYNC

**System capability:** SystemCapability.GameService.GameNearby

**Since:** 5.1.0(18)

**Parameters:**

| **Parameter** | **Type** | **Mandatory** | **Description** |
| --- | --- | --- | --- |
| packageData | [PackageData](#packagedata) | Yes | Package data to be transferred. |

**Returns:**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes:**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-gameservice) and [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 201 | Permission denied. |
| 401 | Parameter error. Possible causes: 3. Parameter verification failed. |
| 1018300001 | System internal error. |
| 1018300003 | Invalid request. |

**Example:**

```
import { hilog } from '@kit.PerformanceAnalysisKit';
import { gameNearbyTransfer } from '@kit.GameServiceKit';
import { BusinessError } from '@kit.BasicServicesKit';

let packageData: gameNearbyTransfer.PackageData = {
  name: 'xxx',
  version: '1.0.1',
  files: []
};
packageData.files.push({ srcPath: '/xxx/xxxx/a.db', destPath: 'xxxx/b.db' });
try {
  // Start to transfer package data.
  gameNearbyTransfer.transferPackageData(packageData).then(() => {
    hilog.info(0x0000, 'nearby', `transferPackageData success`);
  }).catch((err: BusinessError) => {
    hilog.error(0x0000, 'nearby', `transferPackageData failed. Code: ${err.code}, message: ${err.message}`);
  });
} catch (error) {
  let err = error as BusinessError;
  hilog.error(0x0000, 'nearby', `transferPackageData exception. Code: ${err.code}, message: ${err.message}`);
}
```

#### gameNearbyTransfer.destroy

destroy(): Promise<void>

Destroys the nearby transfer service if it is no longer used. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.GameService.GameNearby

**Since:** 5.1.0(18)

**Returns:**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Example:**

```
import { hilog } from '@kit.PerformanceAnalysisKit';
import { gameNearbyTransfer } from '@kit.GameServiceKit';
import { BusinessError } from '@kit.BasicServicesKit';

// Destroy the service.
try {
  gameNearbyTransfer.destroy().then(() => {
    hilog.info(0x0000, 'nearby', `destroy success`);
  }).catch((err: BusinessError) => {
    hilog.error(0x0000, 'nearby', `destroy failed. Code: ${err.code}, message: ${err.message}`);
  });
} catch (error) {
  let err = error as BusinessError;
  hilog.error(0x0000, 'nearby', `destroy exception. Code: ${err.code}, message: ${err.message}`);
}
```

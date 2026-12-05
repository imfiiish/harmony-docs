---
title: "Transferring Resource Packages"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/gameservice-nearbytransfer-resource-package
fileName: gameservice-nearbytransfer-resource-package
lang: en
section: "Guides and API references > Guides > Application Services > Game Service Kit > (Optional) Game Nearby Transfer > Development Procedure"
updated: "2026-12-02 11:49:25"
---
# Transferring Resource Packages

Since API version 26.0.0, the process of transferring resource packages has been updated. You no longer need to manually bind devices. Instead, you can directly initiate the transfer using the Tap to Transfer feature and determine whether a device is the sender or receiver based on the information in the **want** parameter.

The nearby transfer capability enables players who have installed the same game to transfer in-game resource packages to each other, saving mobile data and time for downloading resource packages.

Ensure that the receiver-side game is not running in the foreground when using the nearby transfer service to transfer resource packages. Otherwise, the transfer will fail.

#### Service Process

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/21/v3/1Lm3rkUZQ2OLtnr1gT4Diw/en-us_image_0000002800110380.png?HW-CC-KV=V1&HW-CC-Date=20261205T130458Z&HW-CC-Expire=31536000000&HW-CC-Sign=9A47E1FC7C9546E52E118D06CA2B893AAE637587D575640C311D67247B48B237)

1. The sender-side game calls the following APIs to register listeners:
  - on('connectNotify'): Registers a listener for connection notifications.
  - on('receivePackageInfo'): Registers a listener for package information reception.
  - on('transferNotify'): Registers a listener for transfer notifications.
  - on('error'): Registers a listener for errors.
2. The sender-side nearby transfer service sends a **connectNotify** event callback to the game, indicating that the connection is successfully established.
  Only the sender receives the **connectNotify** callback indicating that the connection is established. For the receiver, receiving the [onCreate()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiability#oncreate) or [onNewWant()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiability#onnewwant) callback indicates that the connection is established.
3. The sender-side game calls [create()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-nearbytransfer#gamenearbytransfercreate) to create a resource package transfer task.
4. The receiver device launches the game, obtains the **want** parameter from the [onCreate()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiability#oncreate) or [onNewWant()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiability#onnewwant) callback, and checks the value of the **isGameNearbyReceiver** parameter in **parameters** of **want**. If the value is **true**, the current device is the receiver.
  If the game is not launched, obtain the [onCreate()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiability#oncreate) callback. If the game is already launched, obtain the [onNewWant()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiability#onnewwant) callback.
5. The receiver-side game calls the following APIs to register listeners:
  - on('connectNotify'): Registers a listener for connection notifications.
  - on('receivePackageInfo'): Registers a listener for package information reception.
  - on('transferNotify'): Registers a listener for transfer notifications.
  - on('error'): Registers a listener for errors.
6. The receiver-side game calls [create()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-nearbytransfer#gamenearbytransfercreate) to create a resource package transfer task.
7. The receiver-side game calls [sendPackageInfo()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-nearbytransfer#gamenearbytransfersendpackageinfo) to send its own file information, such as the version information and package information.
8. The sender-side game receives the **receivePackageInfo** event callback.
9. The sender-side game makes a version comparison. If the comparison result indicates that the packages do not need to be sent, call [destroy()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-nearbytransfer#gamenearbytransferdestroy) to destroy the service.
10. After the sender-side game checks the comparison result and determines that the resource packages need to be sent, call [transferPackageData()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-nearbytransfer#gamenearbytransfertransferpackagedata) to send the packages to the receiver.
11. The sender-side and receiver-side games can obtain information such as the transferred package size, total package size, transfer rate, and remaining transfer time in the **transferNotify** callback. After the transfer is complete, the receiver-side game can obtain the storage directory of the received resource packages and process the transferred resource files.
12. After processing the transferred resource files, call [destroy()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-nearbytransfer#gamenearbytransferdestroy) to destroy the service.
  - The **destroy** API will clear received data. Ensure that the received data has been processed or transferred before you call this API.
  - The historical data will be automatically cleared upon each call to the [create()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-nearbytransfer#gamenearbytransfercreate) API.

#### API Description

For details about the APIs, please refer to [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-nearbytransfer).

| API | Description |
| --- | --- |
| [create](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-nearbytransfer#gamenearbytransfercreate)(createParameters: CreateParameters): Promise<CreateResult> | Creates a nearby transfer service for the game. |
| [on](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-nearbytransfer#gamenearbytransferonconnectnotify)(type: 'connectNotify', callback: Callback<ConnectNotification>): void | Subscribes to the connection notification event. |
| [off](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-nearbytransfer#gamenearbytransferoffconnectnotify)(type: 'connectNotify', callback?: Callback<ConnectNotification>): void | Unsubscribes from the connection notification event. |
| [on](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-nearbytransfer#gamenearbytransferonreceivepackageinfo)(type: 'receivePackageInfo', callback: Callback<PackageInfo>): void | Subscribes to the package information reception event. |
| [off](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-nearbytransfer#gamenearbytransferoffreceivepackageinfo)(type: 'receivePackageInfo', callback?: Callback<PackageInfo>): void | Unsubscribes from the package information reception event. |
| [on](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-nearbytransfer#gamenearbytransferontransfernotify)(type: 'transferNotify', callback: Callback<TransferNotification>): void | Subscribes to the transfer notification event. |
| [off](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-nearbytransfer#gamenearbytransferofftransfernotify)(type: 'transferNotify', callback?: Callback<TransferNotification>): void | Unsubscribes from the transfer notification event. |
| [on](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-nearbytransfer#gamenearbytransferonerror)(type: 'error', callback: Callback<ReturnResult>): void | Subscribes to the error event. |
| [off](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-nearbytransfer#gamenearbytransferofferror)(type: 'error', callback?: Callback<ReturnResult>): void | Unsubscribes from the error event. |
| [sendPackageInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-nearbytransfer#gamenearbytransfersendpackageinfo)(packageInfo: PackageInfo): Promise<void> | Allows the receiver to send its own file information. |
| [transferPackageData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-nearbytransfer#gamenearbytransfertransferpackagedata)(packageData: PackageData): Promise<void> | Transfers package data. |
| [destroy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-nearbytransfer#gamenearbytransferdestroy)(): Promise<void> | Destroys the nearby transfer service created for the game. |

#### Integration Procedure

#### Importing Modules

Import Game Service Kit and common modules.

```
import { abilityAccessCtrl, AbilityConstant, UIAbility, common } from '@kit.AbilityKit';
import { hilog } from '@kit.PerformanceAnalysisKit';
import { gameNearbyTransfer } from '@kit.GameServiceKit';
import { BusinessError } from '@kit.BasicServicesKit';
```

#### Requesting Permissions

Request the **ohos.permission.DISTRIBUTED_DATASYNC** permission for device discovery. For details, please refer to [Requesting User Authorization](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/request-user-authorization).

```
let atManager = abilityAccessCtrl.createAtManager();
let uiAbilityContext = this.getUIContext()?.getHostContext() as common.UIAbilityContext;
try {
  atManager.requestPermissionsFromUser(uiAbilityContext, ['ohos.permission.DISTRIBUTED_DATASYNC']).then((data) => {
    if (data.authResults[0] === 0) {
      // If the user grants the permission, your app can continue the operation.
      hilog.info(0x0000, 'nearby', `ohos.permission.DISTRIBUTED_DATASYNC is granted by user.`);
    } else {
      // If the user denies the permission, inform the user that the permission is required to access the current feature and guide them to enable it in system settings.
      return;
    }
  }).catch((err: BusinessError) => {
    hilog.error(0x0000, 'nearby', `Failed to request permissions from user, code: ${err.code}, message: ${err.message}`);
  })
} catch (error) {
  let err = error as BusinessError;
  hilog.error(0x0000, 'nearby', `request permissions from user exception. Code: ${err.code}, message: ${err.message}`);
}
```

#### Registering Callbacks (Performed by the Sender)

After importing required modules, the sender needs to register callback events.

```
// Register a listener.
function registerCallback() {
  try {
    gameNearbyTransfer.on('connectNotify', connectNotifyCallBack);
    gameNearbyTransfer.on('receivePackageInfo', receivePackageInfoCallBack);
    gameNearbyTransfer.on('transferNotify', transferNotifyCallBack);
    gameNearbyTransfer.on('error', errorCallBack);
  } catch (error) {
    let err = error as BusinessError;
    hilog.error(0x0000, 'nearby', `registerCallback error. Code: ${err.code}, message: ${err.message}`);
  }
}

function connectNotifyCallBack(callback: gameNearbyTransfer.ConnectNotification) {
  // Connection status callback. After receiving the connection-established callback, the receiver calls the sendPackageInfo API to send its own file information, such as the version information and package information.
  hilog.info(0x0000, 'nearby', `connectNotify. State: ${callback.connectState}`);
}

function receivePackageInfoCallBack(callback: gameNearbyTransfer.PackageInfo) {
  // Callback for receiving package information. After receiving the version information from the receiver, the sender compares it with its local version information and determines whether to transfer resource package data based on the comparison result.
  hilog.info(0x0000, 'nearby', `get package info. version: ${callback.version}`);
}

function transferNotifyCallBack(callback: gameNearbyTransfer.TransferNotification) {
  // Transfer callback used to process the transfer progress information.
  hilog.info(0x0000, 'nearby', `get transfer state: ${callback.transferState}`);
}

function errorCallBack(callback: gameNearbyTransfer.ReturnResult) {
  // Error callback used to process the error information.
  hilog.error(0x0000, 'nearby', `Error info. Code: ${callback.code}, message: ${callback.message}`);
}
```

#### Creating a Nearby Transfer Service (Performed by the Sender)

After receiving the connection-established callback, the sender calls [create()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-nearbytransfer#gamenearbytransfercreate) to create a nearby transfer service for the game.

```
function connectNotifyCallBack(callback: gameNearbyTransfer.ConnectNotification) {
  if (callback.connectState == gameNearbyTransfer.ConnectState.CONNECTED) {
    // The sender receives the connection callback and calls the create API.
    let uiAbilityContext = AppStorage.get<common.UIAbilityContext>('context')!;
    let initParam: gameNearbyTransfer.CreateParameters = {
      abilityName: uiAbilityContext.abilityInfo.name,
      context: uiAbilityContext,
      moduleName: uiAbilityContext.abilityInfo.moduleName,
      needShowSystemUI: false,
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
}
```

#### Obtaining the want Parameter and Sending Its Own File Information (Performed by the Receiver)

The receiver launches the game, obtains the **want** parameter from the [onCreate()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiability#oncreate) or [onNewWant()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiability#onnewwant) callback, registers callback events, and calls [create()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-nearbytransfer#gamenearbytransfercreate) to create a nearby transfer service for the game. After the nearby transfer service is created, the receiver calls the [sendPackageInfo()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-nearbytransfer#gamenearbytransfersendpackageinfo) API to send its own file information, such as the version information and package information.

```
export default class EntryAbility extends UIAbility {
  onCreate(want: Want, launchParam: AbilityConstant.LaunchParam): void {
    this.startTransfer(want);
  }

  onNewWant(want: Want, launchParam: AbilityConstant.LaunchParam): void {
    this.startTransfer(want);
  }

  async startTransfer(want: Want) {
    const records = want.parameters;
    if (records) {
      const isGameNearbyReceiver = records.isGameNearbyReceiver as boolean;
      if (isGameNearbyReceiver) {
        // Register a callback and create a nearby transfer service.
        try {
          gameNearbyTransfer.on('connectNotify', connectNotifyCallBack);
          gameNearbyTransfer.on('receivePackageInfo', receivePackageInfoCallBack);
          gameNearbyTransfer.on('transferNotify', transferNotifyCallBack);
          gameNearbyTransfer.on('error', errorCallBack);
        } catch (error) {
          let err = error as BusinessError;
          hilog.error(0x0000, 'nearby', `registerCallback error. Code: ${err.code}, message: ${err.message}`);
        }
        let uiAbilityContext = this.context;
        AppStorage.setOrCreate('context', uiAbilityContext);
        let initParam: gameNearbyTransfer.CreateParameters = {
          abilityName: uiAbilityContext.abilityInfo.name,
          context: uiAbilityContext,
          moduleName: uiAbilityContext.abilityInfo.moduleName,
          needShowSystemUI: false,
        };

        try {
          await gameNearbyTransfer.create(initParam);
        } catch (error) {
          let err = error as BusinessError;
          hilog.error(0x0000, 'nearby', `create exception. Code: ${err.code}, message: ${err.message}`);
        }
        // Send the resource package information to the sender.
        let packageInfo: gameNearbyTransfer.PackageInfo = {
          name: 'com.huawei.xxxx',
          files: [],
          version: '1.1.0',
          extraData: 'extraData'
        };
        let fileInfo: gameNearbyTransfer.FileInfo = {
          path: '/xxx/xxxx/files/data.zip', // Sandbox path.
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
      }
    }
  }
}

function connectNotifyCallBack(callback: gameNearbyTransfer.ConnectNotification) {
  // Connection status callback. When a disconnection callback is received, you can call destroy.
  hilog.info(0x0000, 'nearby', `connectNotify. State: ${callback.connectState}`);
}

function receivePackageInfoCallBack(callback: gameNearbyTransfer.PackageInfo) {
  // Callback for receiving package information. After receiving the version information from the receiver, the sender compares it with its local version information and determines whether to transfer resource package data based on the comparison result.
  hilog.info(0x0000, 'nearby', `get package info. version: ${callback.version}`);
}

function transferNotifyCallBack(callback: gameNearbyTransfer.TransferNotification) {
  // Transfer callback used to process the transfer progress information.
  hilog.info(0x0000, 'nearby', `get transfer state: ${callback.transferState}`);
}

function errorCallBack(callback: gameNearbyTransfer.ReturnResult) {
  // Error callback used to process the error information.
  hilog.error(0x0000, 'nearby', `Error info. Code: ${callback.code}, message: ${callback.message}`);
}
```

#### Transferring the Resource Packages After Comparing Versions (Performed by the Sender)

After receiving the version information from the receiver, the sender compares the version information and determines whether to call the [transferPackageData()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-nearbytransfer#gamenearbytransfertransferpackagedata) API to send the resource package data based on the comparison result. If the resource package data does not need to be sent, directly call the [destroy()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-nearbytransfer#gamenearbytransferdestroy) API to destroy the service.

```
function receivePackageInfoCallBack(callback: gameNearbyTransfer.PackageInfo) {
  const version = callback.version;
  hilog.error(0x0000, 'nearby', `remote version: ${version}`);
  // Compare versions or file hashes to determine whether to send the resource packages.
  let packageInfoResult: gameNearbyTransfer.PackageInfoResult = {
    packageInfoResultCode: gameNearbyTransfer.PackageInfoResultCode.PACKAGE_AVAILABLE_COMPARED
  };
  if (packageInfoResult.packageInfoResultCode === gameNearbyTransfer.PackageInfoResultCode.PACKAGE_UNAVAILABLE_COMPARED) {
    // If the resource packages do not need to be sent, call the destroy API.
    return;
  }
  let packageData: gameNearbyTransfer.PackageData = {
    name: 'com.huawei.gamenearbydemo',
    version: '1.0.0',
    files: [{
      srcPath: '/data/xxxx/a.zip',
      destPath: 'xxxx/a.zip'
    }] // srcPath indicates the path of the file to be sent. For details, please refer to the sandbox path. destPath indicates the path for receiving the file. The complete path is fileStoragePath + destPath.
  };
  try {
    // Send the resource packages.
    gameNearbyTransfer.transferPackageData(packageData).then(() => {
      // Sent successfully.
    }).catch((err: BusinessError) => {
      hilog.error(0x0000, 'nearby', `transferPackageData error Code: ${err.code}, message: ${err.message}`);
    });
  } catch (err) {
    let error = err as BusinessError;
    hilog.error(0x0000, 'nearby', `transferPackageData exception Code: ${error.code}, message: ${error.message}`);
  }
}
```

#### Processing the Resource Package Transfer Progress Information

The sender and receiver process the transfer progress information in the transfer callback. If the transfer is abnormal, call the [destroy()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-nearbytransfer#gamenearbytransferdestroy) API to release and clear resources.

```
function transferNotifyCallBack(callback: gameNearbyTransfer.TransferNotification) {
  if (callback.transferState === gameNearbyTransfer.TransferState.SEND_START ||
    callback.transferState === gameNearbyTransfer.TransferState.RECEIVE_START) {
    // Start the transfer and process as required.
  }
  if (callback.transferState === gameNearbyTransfer.TransferState.SEND_PROCESS) {
    // Process the sending progress, for example, displaying the progress bar and rate.
  }
  if (callback.transferState === gameNearbyTransfer.TransferState.SEND_FINISH) {
    // Sending complete.
  }
  if (callback.transferState === gameNearbyTransfer.TransferState.RECEIVE_PROCESS) {
    // Process the receiving progress, for example, displaying the progress bar and rate.
  }
  if (callback.transferState === gameNearbyTransfer.TransferState.RECEIVE_FINISH) {
    // After the reception is complete, obtain the sandbox path where the resource packages are stored.
    let fileStoragePath = callback.fileStoragePath;
    if (fileStoragePath) {
      hilog.info(0x0000, 'nearby', `get transfer path: ${fileStoragePath}`);
      // Process files in fileStoragePath. After the processing is complete, call destroy to release and clear resources.
    }
  }
  if (callback.transferState === gameNearbyTransfer.TransferState.SEND_ERROR ||
    callback.transferState === gameNearbyTransfer.TransferState.RECEIVE_ERROR) {
    // If the transfer is abnormal, call destroy to release and clear resources.
  }
}
```

#### Destroying the Service After Processing the Received Resource Packages

After processing or transferring the received data, call the [destroy()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-nearbytransfer#gamenearbytransferdestroy) API to destroy the service. To use the nearby transfer service again after it is destroyed, you need to start from [registering callbacks](#registering-callbacks-performed-by-the-sender).

```
function destroy() {
  // Unregister the callback.
  unregisterCallback();
  // Destroy the service.
  try {
    gameNearbyTransfer.destroy().then(() => {
      hilog.info(0x0000, 'nearby', `destroy success`);
    }).catch((err: BusinessError) => {
      hilog.error(0x0000, 'nearby', `destroy failed. Code: ${err.code}, message: ${err.message}`);
    })
  } catch (error) {
    let err = error as BusinessError;
    hilog.error(0x0000, 'nearby', `destroy exception. Code: ${err.code}, message: ${err.message}`);
  }
}

function unregisterCallback() {
  try {
    gameNearbyTransfer.off('connectNotify', connectNotifyCallBack);
    gameNearbyTransfer.off('receivePackageInfo', receivePackageInfoCallBack);
    gameNearbyTransfer.off('transferNotify', transferNotifyCallBack);
    gameNearbyTransfer.off('error', errorCallBack);
  } catch (error) {
    let err = error as BusinessError;
    hilog.error(0x0000, 'nearby', `unregisterCallback error. Code: ${err.code}, message: ${err.message}`);
  }
}

function connectNotifyCallBack(callback: gameNearbyTransfer.ConnectNotification) {
  // Connection status callback. The receiver calls the sendPackageInfo API to send its own file information, such as the version information and package information.
}

function receivePackageInfoCallBack(callback: gameNearbyTransfer.PackageInfo) {
  // Callback for receiving package information. After receiving the version information from the receiver, the sender compares it with its local version information and determines whether to transfer resource package data based on the comparison result.
}

function transferNotifyCallBack(callback: gameNearbyTransfer.TransferNotification) {
  // Transfer callback used to process the transfer progress information.
}

function errorCallBack(callback: gameNearbyTransfer.ReturnResult) {
  // Error callback used to process the error information.
}
```

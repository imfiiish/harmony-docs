---
title: "Configuring Adaptive Game Load Management (ArkTS)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/gameservice-gameperformance-load-adaptation
fileName: gameservice-gameperformance-load-adaptation
lang: en
section: "Guides and API references > Guides > Application Services > Game Service Kit > (Optional) Game Scene Perception > Development Procedure (ArkTS)"
updated: "2026-12-02 11:49:24"
---
# Configuring Adaptive Game Load Management (ArkTS)

Starting from version 5.0.0(12), the game scene perception service supports adaptive game load management.

- Based on granular game scene information, configuration information, and network information provided by the game, together with information about the current workload, the service applies different strategies to optimize system resource scheduling.
- The service obtains system status information from the game device, including temperature trend data and GPU performance information, and provides this information for the game app. The game app can then adjust its settings based on the current device status to optimize the gaming experience when system resources are limited.

#### Service Process

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b0/v3/K_71oZmlRhOWwHF02CObLg/en-us_image_0000002800270310.png?HW-CC-KV=V1&HW-CC-Date=20261205T130458Z&HW-CC-Expire=31536000000&HW-CC-Sign=4465461C6C735AE4596A40F3DE44026840CE580B62319D9677ECA62420E17352)

1. The game calls the [gamePerformance.init()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-gameperformance#gameperformanceinit) API to initialize the game scene perception module after being launched.
2. After the initialization is successful, the game calls the [gamePerformance.on()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-gameperformance#gameperformanceondevicestatechanged) API to register a listener for the device status change event and subscribe to device status change notifications.
3. The game calls the [gamePerformance.updateGameInfo()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-gameperformance#gameperformanceupdategameinfo) API to report game information (including the package, configuration, scene, and network information) to the game scene perception module.
4. The game scene perception module sends the game information to the device system.
5. The device system schedules system resources based on the game information.
6. The device system notifies the game scene perception module of device status changes.
7. The game scene perception module reports the device status changes to the game client.
8. If the subscription is no longer required, the game can call the [gamePerformance.off()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-gameperformance#gameperformanceoffdevicestatechanged) API to cancel the listener for the device status change event.
9. The game calls the [gamePerformance.getDeviceInfoByScope()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-gameperformance#gameperformancegetdeviceinfobyscope) API to proactively query device status information from the game scene perception module.

Mali series GPUs do not support GPU performance information collection. GPU performance information cannot be obtained if you call the API for subscribing to or querying device status information.

#### API Description

For details about the APIs, please refer to [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-gameperformance).

| API | Description |
| --- | --- |
| [init](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-gameperformance#gameperformanceinit)(gamePackageInfo: GamePackageInfo): Promise<void> | Initializes the game scene perception module. This API uses a promise to return the result. |
| [on](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-gameperformance#gameperformanceondevicestatechanged)(type: 'deviceStateChanged', callback: Callback<DeviceInfo>): void | Subscribes to device status changes. This API is used to listen for the **deviceStateChanged** event. |
| [on](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-gameperformance#gameperformanceondevicestatechanged-1)(type: 'deviceStateChanged', callback: Callback<DeviceInfo>, scope: Array<DeviceInfoType>): void | Subscribes to device status changes as required. This API is used to listen for the **deviceStateChanged** event. You can specify the types of device status information to subscribe to by passing a parameter. |
| [updateGameInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-gameperformance#gameperformanceupdategameinfo)<T extends BaseGameInfo>(gameInfo: T): Promise<void> | Updates game information (including the package, configuration, scene, network, and game touch information). This API uses a promise to return the result. |
| [off](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-gameperformance#gameperformanceoffdevicestatechanged)(type: 'deviceStateChanged', callback?: Callback<DeviceInfo>): void | Unsubscribes from device status changes. This API is used to unsubscribe from the **deviceStateChanged** event. |
| [getDeviceInfoByScope](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-gameperformance#gameperformancegetdeviceinfobyscope)(scope: Array<DeviceInfoParameter>): Promise<DeviceInfo> | Queries device status information. |

#### Integration Procedure

#### Importing Modules

Import Game Service Kit and common modules.

```
import { gamePerformance } from '@kit.GameServiceKit';
import { hilog } from '@kit.PerformanceAnalysisKit';
import { BusinessError } from '@kit.BasicServicesKit';
```

#### Performing Initialization

After importing the required modules, call the [init()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-gameperformance#gameperformanceinit) API to initialize the game scene perception module.

Before calling other APIs, you must first call the **init** API. If the initialization is not performed or fails, other APIs cannot be called.

```
let gamePackageInfo: gamePerformance.GamePackageInfo = {
  messageType: 0,
  bundleName: 'com.example.demo', // Replace it with the actual game package name.
  appVersion: '1.0'
};
try {
  gamePerformance.init(gamePackageInfo).then(() => {
    // Initialization successful.
    hilog.info(0x0001, 'demo', `Succeeded in initializing.`);
  });
} catch (error) {
  // Initialization failed.
  let err = error as BusinessError;
  hilog.error(0x0001, 'demo', `Failed to initialize. Code: ${err.code}, message: ${err.message}`);
}
```

#### Subscribing to Device Status Changes

You can call the [on()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-gameperformance#gameperformanceondevicestatechanged) API to subscribe to the device status change event and obtain notifications of device status changes (such as the temperature control level).

```
function onDeviceStateChange(data:gamePerformance.DeviceInfo) {
  // Device details.
  hilog.info(0x0001, 'demo', `device state changed. tempLevel is ${data.tempLevel}`);
}

// Subscribe to the deviceStateChanged event.
try {
  gamePerformance.on('deviceStateChanged', onDeviceStateChange);
} catch (error) {
  // Subscription failed.
  let err = error as BusinessError;
  hilog.error(0x0001, 'demo', `Failed to subscribe. Code: ${err.code}, message: ${err.message}`);
}
```

Currently, two types of device status data can be subscribed to: GPU and temperature change trend. You can also call the [on()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-gameperformance#gameperformanceondevicestatechanged-1) API to subscribe to the data as required. For example, you can subscribe to only GPU data.

```
function onDeviceStateChange(data:gamePerformance.DeviceInfo) {
  // The data contains only gpuInfo.
  hilog.info(0x0001, 'demo', `device state changed. tempLevel is ${data.tempLevel}`);
}

// Subscribe to the deviceStateChanged event.
try {
  let types:Array<gamePerformance.DeviceInfoType> = [gamePerformance.DeviceInfoType.GPU];
  gamePerformance.on('deviceStateChanged', onDeviceStateChange, types);
} catch (error) {
  // Subscription failed.
  let err = error as BusinessError;
  hilog.error(0x0001, 'demo', `Failed to subscribe. Code: ${err.code}, message: ${err.message}`);
}
```

#### Reporting Game Information

After the initialization is successful, you can call the [updateGameInfo()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-gameperformance#gameperformanceupdategameinfo) API to report game information (including the package, configuration, scene, and network information). To report custom data, you can call the [addGameCustomData()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-gameperformance#gameperformanceaddgamecustomdata) API.

```
// Updating game scene information is used as an example.
let gameSceneInfo: gamePerformance.GameSceneInfo = {
  messageType: 2,
  sceneID: 7,
  importanceLevel: 4
};
try {
  gamePerformance.updateGameInfo(gameSceneInfo).then(() => {
    // The game scene information is successfully updated.
    hilog.info(0x0001, 'demo', `Succeeded in updating.`);
  });
} catch (error) {
  // Failed to update the game scene information.
  let err = error as BusinessError;
  hilog.error(0x0001, 'demo', `Failed to update. Code: ${err.code}, message: ${err.message}`);
}
```

#### Unsubscribing from Device Status Changes

If the subscription is no longer required, you can call the [off()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-gameperformance#gameperformanceoffdevicestatechanged) API to unsubscribe from device status changes.

```
function onDeviceStateChange(data:gamePerformance.DeviceInfo) {
  // Device details.
  hilog.info(0x0001, 'demo', `device state changed. tempLevel is ${data.tempLevel}`);
}

// Unsubscribe from the deviceStateChanged event.
try {
  gamePerformance.off('deviceStateChanged', onDeviceStateChange);
} catch (error) {
  // Unsubscription failed.
  let err = error as BusinessError;
  hilog.error(0x0001, 'demo', `Failed to unsubscribe. Code: ${err.code}, message: ${err.message}`);
}

// Cancel all subscriptions for the deviceStateChanged event.
try {
  gamePerformance.off('deviceStateChanged');
} catch (error) {
  // Unsubscription failed.
  let err = error as BusinessError;
  hilog.error(0x0001, 'demo', `Failed to unsubscribe. Code: ${err.code}, message: ${err.message}`);
}
```

#### Querying Device Status Information

In addition to subscribing to device status changes, you can also call the [getDeviceInfoByScope()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-gameperformance#gameperformancegetdeviceinfobyscope) API to proactively query the device status.

```
// Query the device status.
try {
  let gpuParam: gamePerformance.DeviceInfoParameter = {
    deviceInfoType: gamePerformance.DeviceInfoType.GPU
  };
  let thermalParam: gamePerformance.DeviceInfoParameter = {
    deviceInfoType: gamePerformance.DeviceInfoType.THERMAL
  };
  let gameInfos: Array<gamePerformance.DeviceInfoParameter> = [gpuParam, thermalParam];
  gamePerformance.getDeviceInfoByScope(gameInfos).then((deviceInfo:gamePerformance.DeviceInfo) => {
    hilog.info(0x0001, 'demo', `Succeeded in querying device info. tempLevel is ${deviceInfo.tempLevel}`);
  });
} catch (error) {
  // Query failed.
  let err = error as BusinessError;
  hilog.error(0x0001, 'demo', `Failed to query. Code: ${err.code}, message: ${err.message}`);
}
```

The active query API also supports on-demand query, such as querying only temperature change trend data.

```
// Query only the device temperature data.
try {
  let thermalParam: gamePerformance.DeviceInfoParameter = {
    deviceInfoType: gamePerformance.DeviceInfoType.THERMAL
  };
  let gameInfos: Array<gamePerformance.DeviceInfoParameter> = [thermalParam];
  gamePerformance.getDeviceInfoByScope(gameInfos).then((deviceInfo:gamePerformance.DeviceInfo) => {
    // The query result does not contain gpuInfo.
    hilog.info(0x0001, 'demo', `Succeeded in querying device info. tempLevel is ${deviceInfo.tempLevel}`);
  });
} catch (error) {
  // Query failed.
  let err = error as BusinessError;
  hilog.error(0x0001, 'demo', `Failed to query. Code: ${err.code}, message: ${err.message}`);
}
```

Querying the temperature change trend requires historical data for calculation. Before calling this API, ensure that the device has been running for at least 1 minute. Otherwise, error code 1010300003 will be returned.

---
title: "gameBuddyService (Game Buddy Service)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/graphics-accelerate-gamebuddyservice
fileName: graphics-accelerate-gamebuddyservice
lang: en
section: "Guides and API references > API references > Graphics > Graphics Accelerate Kit > ArkTS API"
updated: "2026-12-02 11:53:39"
---
# gameBuddyService (Game Buddy Service)

This module provides the game buddy service capability.

**Since:** 26.0.0

#### Modules to Import

```
import { gameBuddyService } from '@kit.GraphicsAccelerateKit';
```

#### GameApplicationStatus

Describes game app states.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.GraphicsGame.RenderAccelerate

**Since:** 26.0.0

| **Name** | **Value** | **Description** |
| --- | --- | --- |
| FOREGROUND | 1 | The game app is running in the foreground. |
| BACKGROUND | 2 | The game app is running in the background. |
| TERMINATED | 3 | The game app has been terminated. |
| BUDDY_TERMINATED | 4 | The game buddy service has been terminated. |

#### GameApplicationStatusInfo

Describes the status of the currently running game app.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.GraphicsGame.RenderAccelerate

**Since:** 26.0.0

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| gameBundle | string | No | No | Game app name. |
| status | [GameApplicationStatus](#gameapplicationstatus) | No | No | Game app status. |

#### onGameApplicationStatus

onGameApplicationStatus(callback: Callback<GameApplicationStatusInfo>): void

Registers a listener for game app status change events. This API uses an asynchronous callback to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permission:** ohos.permission.ACCESS_GAME_BUDDY_SERVICE

**System capability:** SystemCapability.GraphicsGame.RenderAccelerate

**Device behavior difference:** This API supports a narrower range of device types (phones) than the underlying system capability (phones, tablets, and TVs). This API can be called only on phones.

**Since:** 26.0.0

**Parameters**

| **Parameter** | **Type** | Mandatory | Description |
| --- | --- | --- | --- |
| callback | Callback<[GameApplicationStatusInfo](#gameapplicationstatusinfo)> | Yes | Callback used to return the [GameApplicationStatusInfo](#gameapplicationstatusinfo) object. |

**Error codes**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-graphics-accelerate).

| ID | Error Message |
| --- | --- |
| 201 | Permission verification failed. The application does not have the permission required to call the API. |
| 1009503001 | The game buddy service is initializing, please retry later. |
| 1009503002 | No game is running, or the current game is not supported by the game buddy service. Please launch a supported game first. |

**Example**

```
import { gameBuddyService } from '@kit.GraphicsAccelerateKit';
import { hilog } from '@kit.PerformanceAnalysisKit';

// Register an anonymous function.
try {
  gameBuddyService.onGameApplicationStatus((statusInfo) => {
    hilog.info(0x0000, 'gameBuddyService', `Game application status changed: ${statusInfo.status}`);
  });
} catch (err) {
  hilog.error(0x0000, 'gameBuddyService', `failed to register listener, errorCode: ${err.code}, errorMessage: ${err.message}`);
}

// Register a specific function.
let statusCallback = (statusInfo: gameBuddyService.GameApplicationStatusInfo) => {
  hilog.info(0x0000, 'gameBuddyService', `Game application status changed: ${statusInfo.status}`);
};
try {
  gameBuddyService.onGameApplicationStatus(statusCallback);
} catch (err) {
  hilog.error(0x0000, 'gameBuddyService', `failed to register listener, errorCode: ${err.code}, errorMessage: ${err.message}`);
}
```

#### offGameApplicationStatus

offGameApplicationStatus(callback?: Callback<GameApplicationStatusInfo>): void

Deregisters a listener for game app status change events. This API uses an asynchronous callback to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permission:** ohos.permission.ACCESS_GAME_BUDDY_SERVICE

**System capability:** SystemCapability.GraphicsGame.RenderAccelerate

**Device behavior difference:** This API supports a narrower range of device types (phones) than the underlying system capability (phones, tablets, and TVs). This API can be called only on phones.

**Since:** 26.0.0

**Parameters**

| **Parameter** | **Type** | Mandatory | Description |
| --- | --- | --- | --- |
| callback | Callback<[GameApplicationStatusInfo](#gameapplicationstatusinfo)> | No | Callback used to return the [GameApplicationStatusInfo](#gameapplicationstatusinfo) object. The callback must be the same as that passed for registration. If this parameter is not specified, all registered callback event listeners will be unregistered. |

**Error codes**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 201 | Permission verification failed. The application does not have the permission required to call the API. |

**Example**

```
import { gameBuddyService } from '@kit.GraphicsAccelerateKit';
import { hilog } from '@kit.PerformanceAnalysisKit';

// Call an anonymous function or no callback to deregister all event listeners.
// No callback
try {
  gameBuddyService.offGameApplicationStatus();
} catch (err) {
  hilog.error(0x0000, 'gameBuddyService', `failed to cancel register listener, errorCode: ${err.code}, errorMessage: ${err.message}`);
}

// Anonymous function
try {
  gameBuddyService.offGameApplicationStatus((statusInfo) => {
    hilog.info(0x0000, 'gameBuddyService', `Game application status: ${statusInfo.status}`);
  });
} catch (err) {
  hilog.error(0x0000, 'gameBuddyService', `failed to cancel register listener, errorCode: ${err.code}, errorMessage: ${err.message}`);
}

// If a specific function is registered, only the listener of this function is deregistered.
let statusCallback = (statusInfo:gameBuddyService.GameApplicationStatusInfo) => {
  hilog.info(0x0000, 'gameBuddyService', `Game application status changed: ${statusInfo.status}`);
};
try {
  gameBuddyService.offGameApplicationStatus( statusCallback );
} catch (err) {
  hilog.error(0x0000, 'gameBuddyService', `failed to cancel register listener, errorCode: ${err.code}, errorMessage: ${err.message}`);
}
```

#### onGameSnapshot

onGameSnapshot(callback: Callback<number>): void

Registers a listener for game app screenshot events. This API uses an asynchronous callback to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permission:** ohos.permission.ACCESS_GAME_BUDDY_SERVICE

**System capability:** SystemCapability.GraphicsGame.RenderAccelerate

**Device behavior difference:** This API supports a narrower range of device types (phones) than the underlying system capability (phones, tablets, and TVs). This API can be called only on phones.

**Since:** 26.0.0

**Parameters**

| **Parameter** | **Type** | Mandatory | Description |
| --- | --- | --- | --- |
| callback | Callback<number> | Yes | Callback used to return the file descriptor. |

**Error codes**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-graphics-accelerate).

| ID | Error Message |
| --- | --- |
| 201 | Permission verification failed. The application does not have the permission required to call the API. |
| 1009503001 | The game buddy service is initializing, please retry later. |
| 1009503002 | No game is running, or the current game is not supported by the game buddy service. Please launch a supported game first. |

**Example**

```
import { gameBuddyService } from '@kit.GraphicsAccelerateKit';
import { hilog } from '@kit.PerformanceAnalysisKit';

// Register an anonymous function.
try {
  gameBuddyService.onGameSnapshot((fd) => {
    hilog.info(0x0000, 'gameBuddyService', `Game snapshot fd: ${fd}`);
  });
} catch (err) {
  hilog.error(0x0000, 'gameBuddyService', `failed to register listener, errorCode: ${err.code}, errorMessage: ${err.message}`);
}

// Register a specific function.
let snapShotCallback = (fd: number) => {
  hilog.info(0x0000, 'gameBuddyService', `Game snapshot fd: ${fd}`);
};
try {
  gameBuddyService.onGameSnapshot(snapShotCallback);
} catch (err) {
  hilog.error(0x0000, 'gameBuddyService', `failed to register listener, errorCode: ${err.code}, errorMessage: ${err.message}`);
}
```

#### offGameSnapshot

offGameSnapshot(callback?: Callback<number>): void

Deregisters a listener for game app screenshot events. This API uses an asynchronous callback to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permission:** ohos.permission.ACCESS_GAME_BUDDY_SERVICE

**System capability:** SystemCapability.GraphicsGame.RenderAccelerate

**Device behavior difference:** This API supports a narrower range of device types (phones) than the underlying system capability (phones, tablets, and TVs). This API can be called only on phones.

**Since:** 26.0.0

**Parameters**

| **Parameter** | **Type** | Mandatory | Description |
| --- | --- | --- | --- |
| callback | Callback<number> | No | Callback used to return the file descriptor. The callback must be the same as that passed for registration. If this parameter is not specified, all registered callback event listeners will be unregistered. |

**Error codes**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 201 | Permission verification failed. The application does not have the permission required to call the API. |

**Example**

```
import {gameBuddyService} from '@kit.GraphicsAccelerateKit';
import { hilog } from '@kit.PerformanceAnalysisKit';

// Call an anonymous function or no callback to deregister all event listeners.
// No callback
try {
  gameBuddyService.offGameSnapshot();
} catch (err) {
  hilog.error(0x0000, 'gameBuddyService', `failed to cancel register listener, errorCode: ${err.code}, errorMessage: ${err.message}`);
}

// Anonymous function
try {
  gameBuddyService.offGameSnapshot((fd) => {
    hilog.info(0x0000, 'gameBuddyService', `Game snapshot fd: ${fd}`);
  });
} catch (err) {
  hilog.error(0x0000, 'gameBuddyService', `failed to cancel register listener, errorCode: ${err.code}, errorMessage: ${err.message}`);
}

// If a specific function is registered, only the listener of this function is deregistered.
let snapShotCallback = (fd: number) => {
  hilog.info(0x0000, 'gameBuddyService', `Game snapshot fd: ${fd}`);
};
try {
  gameBuddyService.offGameSnapshot(snapShotCallback);
} catch (err) {
  hilog.error(0x0000, 'gameBuddyService', `failed to cancel register listener, errorCode: ${err.code}, errorMessage: ${err.message}`);
}
```

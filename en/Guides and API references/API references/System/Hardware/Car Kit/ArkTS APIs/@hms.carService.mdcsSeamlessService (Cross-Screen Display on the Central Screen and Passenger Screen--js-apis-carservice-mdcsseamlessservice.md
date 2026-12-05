---
title: "@hms.carService.mdcsSeamlessService (Cross-Screen Display on the Central Screen and Passenger Screen)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-carservice-mdcsseamlessservice
fileName: js-apis-carservice-mdcsseamlessservice
lang: en
section: "Guides and API references > API references > System > Hardware > Car Kit > ArkTS APIs"
updated: "2026-12-02 12:01:40"
---
# @hms.carService.mdcsSeamlessService (Cross-Screen Display on the Central Screen and Passenger Screen)

This module provides the capability of displaying content on the central screen and passenger screen. It allows the same content to be displayed on both screens of the same app, and automatically schedules the foreground app window under specific conditions.

**Since:** 26.0.1

#### Modules to Import

```
import { mdcsSeamlessService } from '@kit.CarKit';
import { hilog } from '@kit.PerformanceAnalysisKit';
```

#### mdcsSeamlessService.isSupportSeamlessShow

isSupportSeamlessShow(): boolean

Checks whether the current CDC supports cross-screen display on the central screen and passenger screen.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.vehicle.MDCS_SEAMLESS_SHOW

**System capability:** SystemCapability.CarService.Core

**Since:** 26.0.1

**Returns**

| Type | Description |
| --- | --- |
| boolean | The value **true** indicates that the CDC supports cross-screen display on the central screen and passenger screen, and the value **false** indicates the opposite. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 201 | Permission verification failed. The application does not have the permission required to call the API. |

**Sample code**

```
import { mdcsSeamlessService } from '@kit.CarKit';
import { hilog } from '@kit.PerformanceAnalysisKit';

const isSupport: boolean = await mdcsSeamlessService.isSupportSeamlessShow();
hilog.info(0x0000, 'testTag', `isSupportSeamlessShow: ${isSupport}`);
```

#### mdcsSeamlessService.hasSeamlessShowTask

hasSeamlessShowTask(): boolean

Checks whether a cross-screen display task exists on the central screen and passenger screen.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.vehicle.MDCS_SEAMLESS_SHOW

**System capability:** SystemCapability.CarService.Core

**Since:** 26.0.1

**Returns**

| Type | Description |
| --- | --- |
| boolean | The value **true** indicates that a cross-screen display task exists on the central screen and passenger screen, and the value **false** indicates the opposite. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 201 | Permission verification failed. The application does not have the permission required to call the API. |
| 801 | Capability not supported. Failed to call the API due to limited device capabilities. |

**Sample code**

```
import { mdcsSeamlessService } from '@kit.CarKit';
import { hilog } from '@kit.PerformanceAnalysisKit';

const hasTask: boolean = await mdcsSeamlessService.hasSeamlessShowTask();
hilog.info(0x0000, 'testTag', `hasSeamlessShowTask: ${hasTask}`);
```

#### mdcsSeamlessService.startSeamlessShow

startSeamlessShow(callback: OnEndForegroundSeamlessShow): boolean

Initiates cross-screen display on the central screen and passenger screen for the current app. This API uses an asynchronous callback to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.vehicle.MDCS_SEAMLESS_SHOW

**System capability:** SystemCapability.CarService.Core

**Since:** 26.0.1

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callback | [OnEndForegroundSeamlessShow](#onendforegroundseamlessshow) | Yes | Callback triggered when a user opens a new app on the central screen or passenger screen, or a screen turns off, causing the cross-screen app window to be pushed to the background. **err** is **undefined**. Otherwise, **err** is an error object. |

**Returns**

| Type | Description |
| --- | --- |
| boolean | The value **true** indicates that the cross-screen display is successfully initiated on the central screen and passenger screen, and the value **false** indicates that the operation fails. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 201 | Permission verification failed. The application does not have the permission required to call the API. |
| 801 | Capability not supported. Failed to call the API due to limited device capabilities. |

**Sample code**

```
import { mdcsSeamlessService } from '@kit.CarKit';
import { hilog } from '@kit.PerformanceAnalysisKit';

const endForegroundCallback: mdcsSeamlessService.OnEndForegroundSeamlessShow = () => {
  hilog.info(0x0000, 'testTag', 'Seamless show ended, moved to background');
};

const result: boolean = await mdcsSeamlessService.startSeamlessShow(endForegroundCallback);
hilog.info(0x0000, 'testTag', `startSeamlessShow result: ${result}`);
```

#### mdcsSeamlessService.stopSeamlessShow

stopSeamlessShow(): boolean

Stops cross-screen display on the central screen and passenger screen for the current app and closes the app.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.vehicle.MDCS_SEAMLESS_SHOW

**System capability:** SystemCapability.CarService.Core

**Since:** 26.0.1

**Returns**

| Type | Description |
| --- | --- |
| boolean | The value **true** indicates that the cross-screen display on the central screen and passenger screen is stopped and the app is closed, and the value **false** indicates that the operation fails. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 201 | Permission verification failed. The application does not have the permission required to call the API. |
| 801 | Capability not supported. Failed to call the API due to limited device capabilities. |

**Sample code**

```
import { mdcsSeamlessService } from '@kit.CarKit';
import { hilog } from '@kit.PerformanceAnalysisKit';

const result: boolean = await mdcsSeamlessService.stopSeamlessShow();
hilog.info(0x0000, 'testTag', `stopSeamlessShow result: ${result}`);
```

#### mdcsSeamlessService.moveSeamlessTaskToBackground

moveSeamlessTaskToBackground(): boolean

Pushes the cross-screen app window that is being displayed on the central screen and passenger screen to the background.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.vehicle.MDCS_SEAMLESS_SHOW

**System capability:** SystemCapability.CarService.Core

**Since:** 26.0.1

**Returns**

| Type | Description |
| --- | --- |
| boolean | The value **true** indicates that the app window is successfully pushed to the background, and the value **false** indicates that the operation fails. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 201 | Permission verification failed. The application does not have the permission required to call the API. |
| 801 | Capability not supported. Failed to call the API due to limited device capabilities. |

**Sample code**

```
import { mdcsSeamlessService } from '@kit.CarKit';
import { hilog } from '@kit.PerformanceAnalysisKit';

const result: boolean = await mdcsSeamlessService.moveSeamlessTaskToBackground();
hilog.info(0x0000, 'testTag', `moveSeamlessTaskToBackground result: ${result}`);
```

#### OnEndForegroundSeamlessShow

type OnEndForegroundSeamlessShow = () => void

Callback triggered when a user opens a new app on the central screen or passenger screen, or a screen turns off, causing the cross-screen app window to be pushed to the background.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.CarService.Core

**Since:** 26.0.1

**Sample code**

```
import { mdcsSeamlessService } from '@kit.CarKit';
import { hilog } from '@kit.PerformanceAnalysisKit';

const endForegroundCallback: mdcsSeamlessService.OnEndForegroundSeamlessShow = () => {
  hilog.info(0x0000, 'testTag', 'Seamless show ended, moved to background');
};

const result: boolean = await mdcsSeamlessService.startSeamlessShow(endForegroundCallback);
hilog.info(0x0000, 'testTag', `startSeamlessShow result: ${result}`);
```

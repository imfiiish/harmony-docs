---
title: "assetDownloadManager (Resource Package Download Management)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/graphics-accelerate-assetdownloadmanager
fileName: graphics-accelerate-assetdownloadmanager
lang: en
section: "Guides and API references > API references > Graphics > Graphics Accelerate Kit > ArkTS API"
updated: "2026-12-02 11:53:39"
---
# assetDownloadManager (Resource Package Download Management)

This module provides the asset download management capability.

**Since:** 5.1.0(18)

#### Modules to Import

```
import { assetDownloadManager } from '@kit.GraphicsAccelerateKit';
```

#### DownloadFault

Enumerates the causes of asset download failures.

**Model restriction:** APIs of this module can be used only in the stage model.

**System capability:** SystemCapability.GraphicsGame.AssetAcceleration

**Since:** 5.1.0(18)

| Name | Value | Description |
| --- | --- | --- |
| FAULT_FILE_ALREADY_EXISTS | 0 | The asset already exists. |
| FAULT_FILE_ERROR | 1 | The file operation failed. |
| FAULT_INSUFFICIENT_SPACE | 2 | Insufficient memory space on the user device. |
| FAULT_DISCONNECT | 3 | Network connection lost or disconnected during download. |
| FAULT_TIMEOUT | 4 | Download timeout, for example, HTTP 408 request timeout or 504 gateway timeout. |
| FAULT_PROTOCOL | 5 | HTTP protocol error, for example, HTTP 500 internal server error or HTTP 400 bad request. |
| FAULT_DNS | 6 | DNS domain name resolution error. Unable to resolve the server address. |
| FAULT_SSL | 7 | SSL/TLS certificate error. |
| FAULT_REDIRECT | 8 | Redirect error, for example, too many redirects or invalid redirect URL. |
| FAULT_UNKNOWN | 9 | Unknown error. |

#### State

Enumerates the statuses of an asset download task.

**Model restriction:** APIs of this module can be used only in the stage model.

**System capability:** SystemCapability.GraphicsGame.AssetAcceleration

**Since:** 5.1.0(18)

| Name | Value | Description |
| --- | --- | --- |
| CREATED | 0 | A download task is created. |
| WAITING | 1 | A download task is waiting for execution. |
| DOWNLOADING | 2 | A download task is downloading assets. |
| PAUSED | 3 | A download task is paused. |
| FINISHED | 4 | A download task is finished. |
| FAILED | 5 | A download task failed. |

#### AssetDownloadConfig

Describes the configuration information about an asset download task.

**Model restriction:** APIs of this module can be used only in the stage model.

**System capability:** SystemCapability.GraphicsGame.AssetAcceleration

**Since:** 5.1.0(18)

| **Name** | **Type** | Read-Only | Optional | **Description** |
| --- | --- | --- | --- | --- |
| identifier | string | No | No | Task ID which uniquely identifies a download task. It contains a maximum of 64 bytes. |
| url | string | No | No | URL of the current download task. The value must start with **http** or **https** and can contain a maximum of 512 bytes. The domain name in the URL must comply with the domain name trustlist requirements. - For a third-party CDN: Go to AppGallery Connect to check the configured CDN domain name trustlist. For details, please refer to [Creating a Download Task](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/graphics-accelerate-assetdownload-release#creating-a-download-task). - For a Huawei CDN: The domain name trustlist will be automatically configured based on the asset download task. |
| isEssential | boolean | No | No | Indicates whether an asset is essential. - **false**: no (default value) - **true**: yes The priority of downloading essential assets is higher than that of downloading non-essential assets. |
| groupId | string | No | Yes | Group ID, which is used to identify the asset version information. It contains a maximum of 32 bytes. The default value is an empty string. |
| fileName | string | No | Yes | File name of an asset to be downloaded. If this parameter is set, the temporary file downloaded by the system is named after the parameter value. If this parameter is not set, the downloaded file will be named after the task ID. The value contains a maximum of 128 bytes. The default value is an empty string. |
| begins | number | No | Yes | Start byte position of an HTTP range request. The default value is **0**. |
| ends | number | No | Yes | End byte position of an HTTP range request. The default value is **0**. The minimum value must be greater than or equal to the value of **begins**. |
| userData | string | No | Yes | Extended field that can be customized. It contains a maximum of 1024 bytes. The default value is an empty string. |

#### AssetDownloadTask

Describes the information about an asset download task.

**Model restriction:** APIs of this module can be used only in the stage model.

**System capability:** SystemCapability.GraphicsGame.AssetAcceleration

**Since:** 5.1.0(18)

| **Name** | **Type** | Read-Only | Optional | **Description** |
| --- | --- | --- | --- | --- |
| config | [AssetDownloadConfig](#assetdownloadconfig) | Yes | No | Configuration information about an asset download task, including the task ID, URL, and download priority. |
| taskId | string | Yes | No | Task ID, which is automatically generated by the system to uniquely identify a download task. It contains a maximum of 36 bytes. |
| state | [State](#state) | Yes | No | Resource package download task statuses. |

#### DownloadProgressInfo

Describes the progress of an asset download task.

**Model restriction:** APIs of this module can be used only in the stage model.

**System capability:** SystemCapability.GraphicsGame.AssetAcceleration

**Since:** 5.1.0(18)

| **Name** | **Type** | Read-Only | Optional | **Description** |
| --- | --- | --- | --- | --- |
| downloadTask | [AssetDownloadTask](#assetdownloadtask) | Yes | No | Information about an asset download task. |
| totalBytesWritten | number | Yes | No | Total size of downloaded assets, in bytes. The default value is **0**. |
| totalExpectedBytes | number | Yes | No | Total size of assets to be downloaded, in bytes. The default value is **0**. |

#### DownloadCompletedInfo

Describes the completion information about an asset download task.

**Model restriction:** APIs of this module can be used only in the stage model.

**System capability:** SystemCapability.GraphicsGame.AssetAcceleration

**Since:** 5.1.0(18)

| **Name** | **Type** | Read-Only | Optional | **Description** |
| --- | --- | --- | --- | --- |
| downloadTask | [AssetDownloadTask](#assetdownloadtask) | Yes | No | Information about an asset download task. |
| filePath | string | Yes | No | Local sandbox address of a downloaded file. The value contains a maximum of 512 bytes. |

#### DownloadFailedInfo

Describes the failure information about an asset download task.

**Model restriction:** APIs of this module can be used only in the stage model.

**System capability:** SystemCapability.GraphicsGame.AssetAcceleration

**Since:** 5.1.0(18)

| **Name** | **Type** | Read-Only | Optional | **Description** |
| --- | --- | --- | --- | --- |
| downloadTask | [AssetDownloadTask](#assetdownloadtask) | Yes | No | Information about an asset download task. |
| fault | [DownloadFault](#downloadfault) | Yes | No | Cause of an asset download failure. |

#### assetDownloadManager.on('progress')

on(type: 'progress', callback: Callback<DownloadProgressInfo[]>): void

Subscribes to download progress events. This API uses an asynchronous callback to return the result.

**Model restriction:** APIs of this module can be used only in the stage model.

**System capability:** SystemCapability.GraphicsGame.AssetAcceleration

**Since:** 5.1.0(18)

**Parameters**

| **Parameter** | **Type** | **Mandatory** | **Description** |
| --- | --- | --- | --- |
| type | string | Yes | Event type. The value **progress** indicates a download progress event. |
| callback | Callback<[DownloadProgressInfo[]](#downloadprogressinfo)> | Yes | Callback function, which returns the task progress information. |

**Error codes**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-graphics-accelerate).

| ID | Error Message |
| --- | --- |
| 401 | Parameter error. |
| 1016600000 | The API call from an ExtensionAbility is not allowed. |
| 1016600094 | Task service ability error. |

**Example**

```
import { assetDownloadManager } from '@kit.GraphicsAccelerateKit';

let onProgressCallback = (progressArray: assetDownloadManager.DownloadProgressInfo[]) => {
  console.info('AssetAccelDemo', `onProgressCallback progressArray length: ${progressArray.length}`);
  // Add the logic for handling download progress.
};
// Subscribe to download progress events.
assetDownloadManager.on('progress', onProgressCallback);
```

#### assetDownloadManager.off('progress')

off(type: 'progress', callback?: Callback<DownloadProgressInfo[]>): void

Unsubscribes from download progress events. This API uses an asynchronous callback to return the result.

**Model restriction:** APIs of this module can be used only in the stage model.

**System capability:** SystemCapability.GraphicsGame.AssetAcceleration

**Since:** 5.1.0(18)

**Parameters**

| **Parameter** | **Type** | **Mandatory** | **Description** |
| --- | --- | --- | --- |
| type | string | Yes | Event type. The value **progress** indicates a download progress event. |
| callback | Callback<[DownloadProgressInfo[]](#downloadprogressinfo)> | No | Callback function, which returns the task progress information. Callback to be canceled, which must be the same as that passed upon subscription. If this parameter is not specified, all callbacks currently listening to this event will be canceled. |

**Error codes**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-graphics-accelerate).

| ID | Error Message |
| --- | --- |
| 401 | Parameter error. |
| 1016600000 | The API call from an ExtensionAbility is not allowed. |
| 1016600094 | Task service ability error. |

**Example**

```
import { assetDownloadManager } from '@kit.GraphicsAccelerateKit';

let onProgressCallback = (progressArray: assetDownloadManager.DownloadProgressInfo[]) => {
  console.info('AssetAccelDemo', `onProgressCallback progressArray length: ${progressArray.length}`);
  // Add the logic for handling download progress.
};
// Unsubscribe from download progress events.
assetDownloadManager.off('progress', onProgressCallback);
```

#### assetDownloadManager.on('pause')

on(type: 'pause', callback: Callback<AssetDownloadTask>): void

Subscribes to download pause events. This API uses an asynchronous callback to return the result.

**Model restriction:** APIs of this module can be used only in the stage model.

**System capability:** SystemCapability.GraphicsGame.AssetAcceleration

**Since:** 5.1.0(18)

**Parameters**

| **Parameter** | **Type** | **Mandatory** | **Description** |
| --- | --- | --- | --- |
| type | string | Yes | Event type. The value **pause** indicates a download pause event. |
| callback | Callback<[AssetDownloadTask](#assetdownloadtask)> | Yes | Callback function, which returns the task information. |

**Error codes**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-graphics-accelerate).

| ID | Error Message |
| --- | --- |
| 401 | Parameter error. |
| 1016600000 | The API call from an ExtensionAbility is not allowed. |
| 1016600094 | Task service ability error. |

**Example**

```
import { assetDownloadManager } from '@kit.GraphicsAccelerateKit';

let onPauseCallback = (downloadTaskInfo: assetDownloadManager.AssetDownloadTask) => {
  console.info('AssetAccelDemo', `task identifier = ${downloadTaskInfo.config.identifier} has paused.`);
  // Add the logic for handling download pausing.
};
// Subscribe to download pause events.
assetDownloadManager.on('pause', onPauseCallback);
```

#### assetDownloadManager.off('pause')

off(type: 'pause', callback?: Callback<AssetDownloadTask>): void

Unsubscribes from download pause events. This API uses an asynchronous callback to return the result.

**Model restriction:** APIs of this module can be used only in the stage model.

**System capability:** SystemCapability.GraphicsGame.AssetAcceleration

**Since:** 5.1.0(18)

**Parameters**

| **Parameter** | **Type** | **Mandatory** | **Description** |
| --- | --- | --- | --- |
| type | string | Yes | Event type. The value **pause** indicates a download pause event. |
| callback | Callback<[AssetDownloadTask](#assetdownloadtask)> | No | Callback function, which returns the task progress information. Callback to be canceled, which must be the same as that passed upon subscription. If this parameter is not specified, all callbacks currently listening to this event will be canceled. |

**Error codes**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-graphics-accelerate).

| ID | Error Message |
| --- | --- |
| 401 | Parameter error. |
| 1016600000 | The API call from an ExtensionAbility is not allowed. |
| 1016600094 | Task service ability error. |

**Example**

```
import { assetDownloadManager } from '@kit.GraphicsAccelerateKit';

let onPauseCallback = (downloadTaskInfo: assetDownloadManager.AssetDownloadTask) => {
  console.info('AssetAccelDemo', `task identifier = ${downloadTaskInfo.config.identifier} has paused.`);
  // Add the logic for handling download pausing.
};
// Unsubscribe from download pause events.
assetDownloadManager.off('pause', onPauseCallback);
```

#### assetDownloadManager.on('complete')

on(type: 'complete', callback: Callback<DownloadCompletedInfo>): void

Subscribes to download success events. This API uses an asynchronous callback to return the result.

**Model restriction:** APIs of this module can be used only in the stage model.

**System capability:** SystemCapability.GraphicsGame.AssetAcceleration

**Since:** 5.1.0(18)

**Parameters**

| **Parameter** | **Type** | **Mandatory** | **Description** |
| --- | --- | --- | --- |
| type | string | Yes | Event type. The value **complete** indicates a download success event. |
| callback | Callback<[DownloadCompletedInfo](#downloadcompletedinfo)> | Yes | Callback function, which returns the task completion information. |

**Error codes**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-graphics-accelerate).

| ID | Error Message |
| --- | --- |
| 401 | Parameter error. |
| 1016600000 | The API call from an ExtensionAbility is not allowed. |
| 1016600094 | Task service ability error. |

**Example**

```
import { assetDownloadManager } from '@kit.GraphicsAccelerateKit';

let onCompleteCallback = (completeInfo: assetDownloadManager.DownloadCompletedInfo) => {
  console.info('AssetAccelDemo', `task identifier = ${completeInfo.downloadTask.config.identifier} has completed.`);
  // Add the logic for handling download successes.
};
// Subscribe to download success events.
assetDownloadManager.on('complete', onCompleteCallback);
```

#### assetDownloadManager.off('complete')

off(type: 'complete', callback?: Callback<DownloadCompletedInfo>): void

Unsubscribes from download success events. This API uses an asynchronous callback to return the result.

**Model restriction:** APIs of this module can be used only in the stage model.

**System capability:** SystemCapability.GraphicsGame.AssetAcceleration

**Since:** 5.1.0(18)

**Parameters**

| **Parameter** | **Type** | **Mandatory** | **Description** |
| --- | --- | --- | --- |
| type | string | Yes | Event type. The value **complete** indicates a download success event. |
| callback | Callback<[DownloadCompletedInfo](#downloadcompletedinfo)> | No | Callback function, which returns the task progress information. Callback to be canceled, which must be the same as that passed upon subscription. If this parameter is not specified, all callbacks currently listening to this event will be canceled. |

**Error codes**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-graphics-accelerate).

| ID | Error Message |
| --- | --- |
| 401 | Parameter error. |
| 1016600000 | The API call from an ExtensionAbility is not allowed. |
| 1016600094 | Task service ability error. |

**Example**

```
import { assetDownloadManager } from '@kit.GraphicsAccelerateKit';

let onCompleteCallback = (completeInfo: assetDownloadManager.DownloadCompletedInfo) => {
  console.info('AssetAccelDemo', `task identifier = ${completeInfo.downloadTask.config.identifier} has completed.`);
  // Add the logic for handling download successes.
};
// Unsubscribe from download success events.
assetDownloadManager.off('complete', onCompleteCallback);
```

#### assetDownloadManager.on('fail')

on(type: 'fail', callback: Callback<DownloadFailedInfo>): void

Subscribes to download failure events. This API uses an asynchronous callback to return the result.

**Model restriction:** APIs of this module can be used only in the stage model.

**System capability:** SystemCapability.GraphicsGame.AssetAcceleration

**Since:** 5.1.0(18)

**Parameters**

| **Parameter** | **Type** | **Mandatory** | **Description** |
| --- | --- | --- | --- |
| type | string | Yes | Event callback type. The value is fixed at **fail**, indicating that the asset fails to be downloaded. |
| callback | Callback<[DownloadFailedInfo](#downloadfailedinfo)> | Yes | Callback function, which returns the task failure information. |

**Error codes**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-graphics-accelerate).

| ID | Error Message |
| --- | --- |
| 401 | Parameter error. |
| 1016600000 | The API call from an ExtensionAbility is not allowed. |
| 1016600094 | Task service ability error. |

**Example**

```
import { assetDownloadManager } from '@kit.GraphicsAccelerateKit';

let onFailedCallback = (failedInfo: assetDownloadManager.DownloadFailedInfo) => {
  console.info('AssetAccelDemo', `task identifier = ${failedInfo.downloadTask.config.identifier} has failed.`);
  // Add the logic for handling download failure.
};
// Subscribe to download failure events.
assetDownloadManager.on('fail', onFailedCallback);
```

#### assetDownloadManager.off('fail')

off(type: 'fail', callback?: Callback<DownloadFailedInfo>): void

Unsubscribes from download failure events. This API uses an asynchronous callback to return the result.

**Model restriction:** APIs of this module can be used only in the stage model.

**System capability:** SystemCapability.GraphicsGame.AssetAcceleration

**Since:** 5.1.0(18)

**Parameters**

| **Parameter** | **Type** | **Mandatory** | **Description** |
| --- | --- | --- | --- |
| type | string | Yes | Event cancellation callback type. The value is fixed at **fail**, indicating that the asset fails to be downloaded. |
| callback | Callback<[DownloadFailedInfo](#downloadfailedinfo)> | No | Callback function, which returns the task progress information. Callback to be canceled, which must be the same as that passed upon subscription. If this parameter is not specified, all callbacks currently listening to this event will be canceled. |

**Error codes**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-graphics-accelerate).

| ID | Error Message |
| --- | --- |
| 401 | Parameter error. |
| 1016600000 | The API call from an ExtensionAbility is not allowed. |
| 1016600094 | Task service ability error. |

**Example**

```
import { assetDownloadManager } from '@kit.GraphicsAccelerateKit';

let onFailedCallback = (failedInfo: assetDownloadManager.DownloadFailedInfo) => {
  console.info('AssetAccelDemo', `task identifier = ${failedInfo.downloadTask.config.identifier} has failed.`);
  // Add the logic for handling download failure.
};
// Unsubscribe from download failure events.
assetDownloadManager.off('fail', onFailedCallback);
```

#### assetDownloadManager.fetchManifestUrl

fetchManifestUrl(): Promise<string>

Obtains the list of assets to be downloaded. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permission:** ohos.permission.INTERNET

**System capability:** SystemCapability.GraphicsGame.AssetAcceleration

**Since:** 5.1.0(18)

**Returns**

| Type | Description |
| --- | --- |
| Promise<string> | Promise object. - If the assets are hosted on a Huawei CDN, the asset download list **manifestUrl** is returned. - If the assets are hosted on a third-party CDN, an empty string is returned. |

**Error codes**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-graphics-accelerate).

| ID | Error Message |
| --- | --- |
| 201 | Permission verification failed. The application does not have the permission required to call the API. No Internet permission. |
| 1016600094 | Task service ability error. |

**Example**

```
import { assetDownloadManager } from '@kit.GraphicsAccelerateKit';

async fetchManifestUrl() {
  let manifestUrl : string = '';
  try {
    manifestUrl = await assetDownloadManager.fetchManifestUrl();
    console.info('AssetAccelDemo', `Succeeded in fetching manifestUrl, manifestUrl = ${manifestUrl}`);
  } catch (error) {
    console.error('AssetAccelDemo', `Failed to fetch manifestUrl, errCode: ${error.code}, errMessage: ${error.message}`);
    return;
  }
}
```

#### assetDownloadManager.addAssetDownloadTask

addAssetDownloadTask(context: common.BaseContext, downloadConfig: AssetDownloadConfig): Promise<string>

Adds an asset download task. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permission:** ohos.permission.INTERNET

**System capability:** SystemCapability.GraphicsGame.AssetAcceleration

**Since:** 5.1.0(18)

**Parameters**

| **Parameter** | **Type** | Mandatory | **Description** |
| --- | --- | --- | --- |
| context | [common.BaseContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-basecontext) | Yes | App context. |
| downloadConfig | [AssetDownloadConfig](#assetdownloadconfig) | Yes | Configuration information about an asset download task. |

**Returns**

| Type | Description |
| --- | --- |
| Promise<string> | Promise that returns **taskID** of a download task. It contains a maximum of 36 bytes. |

**Error codes**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-graphics-accelerate).

| ID | Error Message |
| --- | --- |
| 201 | Permission verification failed. The application does not have the permission required to call the API. No Internet permission. |
| 401 | Parameter error. |
| 1016600000 | The API call from an ExtensionAbility is not allowed. |
| 1016600001 | The domain name of the download task is not in the domain name trustlist. |
| 1016600004 | The application task queue is full. |
| 1016600094 | Task service ability error. |

**Example**

```
import { assetDownloadManager } from '@kit.GraphicsAccelerateKit';
import { common } from '@kit.AbilityKit';

async addAssetDownloadTask() {
  // Construct the download task configuration information.
  let assetDownload: assetDownloadManager.AssetDownloadConfig = {
    fileName: 'fileName', // File name of an asset to be downloaded.
    url: 'url', // URL of an asset to be downloaded.
    isEssential: false, // Indicates whether the asset to be downloaded is essential.
    identifier: 'identifier', // Identifier of an asset to be downloaded.
    groupId: 'groupId' // Group ID, which is used to identify the asset version information.
  }
  try {
    // Add an asset download task.
    // Pass a proper context based on the code context.
    const taskId: string = await assetDownloadManager.addAssetDownloadTask(this.getUIContext().getHostContext() as common.Context, assetDownload);
    console.info('AssetAccelDemo', `Succeeded in adding assetDownloadTask`);
  } catch (error) {
    console.error('AssetAccelDemo', `Failed to add assetDownloadTask, errCode:${error.code}, errMessage:${error.message}`);
  }
}
```

#### assetDownloadManager.pauseAssetDownloadTask

pauseAssetDownloadTask(taskId: string): Promise<void>

Pauses an asset download task. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permission:** ohos.permission.INTERNET

**System capability:** SystemCapability.GraphicsGame.AssetAcceleration

**Since:** 5.1.0(18)

**Parameters**

| **Parameter** | **Type** | Mandatory | **Description** |
| --- | --- | --- | --- |
| taskId | string | Yes | Task ID. It contains a maximum of 36 bytes. |

**Returns**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-graphics-accelerate).

| ID | Error Message |
| --- | --- |
| 201 | Permission verification failed. The application does not have the permission required to call the API. No Internet permission. |
| 401 | Parameter error. |
| 1016600000 | The API call from an ExtensionAbility is not allowed. |
| 1016600002 | The task ID or group ID entered during operations such as pause, resume, and fetch does not exist. |
| 1016600003 | The current task status does not support the current operator. |
| 1016600094 | Task service ability error. |

**Example**

```
import { assetDownloadManager } from '@kit.GraphicsAccelerateKit';
import { common } from '@kit.AbilityKit';

async pauseAssetDownloadTask() {
  // Construct the download task configuration information.
  let assetDownload: assetDownloadManager.AssetDownloadConfig = {
    fileName: 'fileName', // File name of an asset to be downloaded.
    url: 'url', // URL of an asset to be downloaded.
    isEssential: false, // Indicates whether the asset to be downloaded is essential.
    identifier: 'identifier', // Identifier of an asset to be downloaded.
    groupId: 'groupId' // Group ID, which is used to identify the asset version information.
  }
  let taskId: string = '';
  try {
    // Add an asset download task.
    // Pass a proper context based on the code context.
    taskId = await assetDownloadManager.addAssetDownloadTask(this.getUIContext().getHostContext() as common.Context, assetDownload);
    console.info('AssetAccelDemo', `Succeeded in adding assetDownloadTask`);
  } catch (error) {
    console.error('AssetAccelDemo', `Failed to add assetDownloadTask, errCode:${error.code}, errMessage:${error.message}`);
    return;
  }
  try {
    // Pause the asset download task based on taskId.
    await assetDownloadManager.pauseAssetDownloadTask(taskId);
    console.info('AssetAccelDemo', `Succeeded in pausing assetDownloadTask`);
  } catch (error) {
    console.error('AssetAccelDemo', `Failed to pause assetDownloadTask, errCode:${error.code}, errMessage:${error.message}`);
    return;
  }
}
```

#### assetDownloadManager.resumeAssetDownloadTask

resumeAssetDownloadTask(taskId: string): Promise<void>

Resumes an asset download task. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permission:** ohos.permission.INTERNET

**System capability:** SystemCapability.GraphicsGame.AssetAcceleration

**Since:** 5.1.0(18)

**Parameters**

| **Parameter** | **Type** | Mandatory | **Description** |
| --- | --- | --- | --- |
| taskId | string | Yes | Task ID. It contains a maximum of 36 bytes. |

**Returns**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-graphics-accelerate).

| ID | Error Message |
| --- | --- |
| 201 | Permission verification failed. The application does not have the permission required to call the API. No Internet permission. |
| 401 | Parameter error. |
| 1016600000 | The API call from an ExtensionAbility is not allowed. |
| 1016600002 | The task ID or group ID entered during operations such as pause, resume, and fetch does not exist. |
| 1016600003 | The current task status does not support the current operator. |
| 1016600094 | Task service ability error. |

**Example**

```
import { assetDownloadManager } from '@kit.GraphicsAccelerateKit';
import { common } from '@kit.AbilityKit';

async resumeAssetDownloadTask() {
  // Construct the download task configuration information.
  let assetDownload: assetDownloadManager.AssetDownloadConfig = {
    fileName: 'fileName', // File name of an asset to be downloaded.
    url: 'url', // URL of an asset to be downloaded.
    isEssential: false, // Indicates whether the asset to be downloaded is essential.
    identifier: 'identifier', // Identifier of an asset to be downloaded.
    groupId: 'groupId' // Group ID, which is used to identify the asset version information.
  }
  let taskId: string = '';
  try {
    // Add an asset download task.
    // Pass a proper context based on the code context.
    taskId = await assetDownloadManager.addAssetDownloadTask(this.getUIContext().getHostContext() as common.Context, assetDownload);
    console.info('AssetAccelDemo', `Succeeded in adding assetDownloadTask`);
  } catch (error) {
    console.error('AssetAccelDemo', `Failed to add assetDownloadTask, errCode:${error.code}, errMessage:${error.message}`);
    return;
  }
  try {
    // Pause the asset download task based on taskId.
    assetDownloadManager.pauseAssetDownloadTask(taskId);
    console.info('AssetAccelDemo', `Succeeded in pausing assetDownloadTask`);
  } catch (error) {
    console.error('AssetAccelDemo', `Failed to pause assetDownloadTask, errCode:${error.code}, errMessage:${error.message}`);
    return;
  }
  try {
    // Resume the asset download task based on taskId.
    await assetDownloadManager.resumeAssetDownloadTask(taskId);
    console.info('AssetAccelDemo', `Succeeded in resuming assetDownloadTask`);
  } catch (error) {
    console.error('AssetAccelDemo', `Failed to resume assetDownloadTask, errCode:${error.code}, errMessage:${error.message}`);
    return;
  }
}
```

#### assetDownloadManager.removeAssetDownloadTask

removeAssetDownloadTask(taskId: string): Promise<void>

Removes an asset download task. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.GraphicsGame.AssetAcceleration

**Since:** 5.1.0(18)

**Parameters**

| **Parameter** | **Type** | Mandatory | **Description** |
| --- | --- | --- | --- |
| taskId | string | Yes | Task ID. It contains a maximum of 36 bytes. |

**Returns**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-graphics-accelerate).

| ID | Error Message |
| --- | --- |
| 401 | Parameter error. |
| 1016600002 | The task ID or group ID entered during operations such as pause, resume, and fetch does not exist. |
| 1016600094 | Task service ability error. |

**Example**

```
import { assetDownloadManager } from '@kit.GraphicsAccelerateKit';
import { common } from '@kit.AbilityKit';

async removeAssetDownloadTask() {
  // Construct the download task configuration information.
  let assetDownload: assetDownloadManager.AssetDownloadConfig = {
    fileName: 'fileName', // File name of an asset to be downloaded.
    url: 'url', // URL of an asset to be downloaded.
    isEssential: false, // Indicates whether the asset to be downloaded is essential.
    identifier: 'identifier', // Identifier of an asset to be downloaded.
    groupId: 'groupId' // Group ID, which is used to identify the asset version information.
  }
  let taskId: string = '';
  try {
    // Add an asset download task.
    // Pass a proper context based on the code context.
    taskId = await assetDownloadManager.addAssetDownloadTask(this.getUIContext().getHostContext() as common.Context, assetDownload);
    console.info('AssetAccelDemo', `Succeeded in adding assetDownloadTask`);
  } catch (error) {
    console.error('AssetAccelDemo', `Failed to add assetDownloadTask, errCode:${error.code}, errMessage:${error.message}`);
    return;
  }
  try {
    // Remove the asset download task based on taskId.
    await assetDownloadManager.removeAssetDownloadTask(taskId);
    console.info('AssetAccelDemo', `Succeeded in removing assetDownloadTask`);
  } catch (error) {
    console.error('AssetAccelDemo', `Failed to remove assetDownloadTask, errCode:${error.code}, errMessage:${error.message}`);
    return;
  }
}
```

#### assetDownloadManager.fetchAllAssetDownloadTasks

fetchAllAssetDownloadTasks(): Promise<AssetDownloadTask[]>

Obtains all asset download tasks, excluding those that have been finished. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.GraphicsGame.AssetAcceleration

**Since:** 5.1.0(18)

**Returns**

| Type | Description |
| --- | --- |
| Promise<[AssetDownloadTask[]](#assetdownloadtask)> | Promise that returns the asset download task list. |

**Error codes**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-graphics-accelerate).

| ID | Error Message |
| --- | --- |
| 1016600094 | Task service ability error. |

**Example**

```
import { assetDownloadManager } from '@kit.GraphicsAccelerateKit';
import { common } from '@kit.AbilityKit';

async fetchAllAssetDownloadTasks() {
  // Construct the download task configuration information.
  let assetDownload: assetDownloadManager.AssetDownloadConfig = {
    fileName: 'fileName', // File name of an asset to be downloaded.
    url: 'url', // URL of an asset to be downloaded.
    isEssential: false, // Indicates whether the asset to be downloaded is essential.
    identifier: 'identifier', // Identifier of an asset to be downloaded.
    groupId: 'groupId' // Group ID, which is used to identify the asset version information.
  }
  let taskId: string = '';
  try {
    // Add an asset download task.
    // Pass a proper context based on the code context.
    taskId = await assetDownloadManager.addAssetDownloadTask(this.getUIContext().getHostContext() as common.Context, assetDownload);
    console.info('AssetAccelDemo', `Succeeded in adding assetDownloadTask`);
  } catch (error) {
    console.error('AssetAccelDemo', `Failed to add assetDownloadTask, errCode:${error.code}, errMessage:${error.message}`);
    return;
  }
  let downloadTaskArr: Array<assetDownloadManager.AssetDownloadTask>;
  try {
    // Obtain all asset download tasks.
    downloadTaskArr = await assetDownloadManager.fetchAllAssetDownloadTasks();
    console.info('AssetAccelDemo', `Succeeded in fetching allAssetDownloadTasks success, downloadTaskArr length:${downloadTaskArr.length}.`);
  } catch (error) {
    console.error('AssetAccelDemo', `Failed to fetch allAssetDownloadTasks, errCode:${error.code}, errMessage:${error.message}`);
    return;
  }
}
```

#### assetDownloadManager.pauseAllAssetDownloadTasks

pauseAllAssetDownloadTasks(): Promise<void>

Pauses all asset download tasks. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permission:** ohos.permission.INTERNET

**System capability:** SystemCapability.GraphicsGame.AssetAcceleration

**Since:** 5.1.0(18)

**Returns**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-graphics-accelerate).

| ID | Error Message |
| --- | --- |
| 201 | Permission verification failed. The application does not have the permission required to call the API. No Internet permission. |
| 1016600000 | The API call from an ExtensionAbility is not allowed. |
| 1016600094 | Task service ability error. |

**Example**

```
import { assetDownloadManager } from '@kit.GraphicsAccelerateKit';
import { common } from '@kit.AbilityKit';

async pauseAllAssetDownloadTasks() {
  // Construct the download task configuration information.
  let assetDownload: assetDownloadManager.AssetDownloadConfig = {
    fileName: 'fileName', // File name of an asset to be downloaded.
    url: 'url', // URL of an asset to be downloaded.
    isEssential: false, // Indicates whether the asset to be downloaded is essential.
    identifier: 'identifier', // Identifier of an asset to be downloaded.
    groupId: 'groupId' // Group ID, which is used to identify the asset version information.
  }
  let taskId: string = '';
  try {
    // Add an asset download task.
    // Pass a proper context based on the code context.
    taskId = await assetDownloadManager.addAssetDownloadTask(this.getUIContext().getHostContext() as common.Context, assetDownload);
    console.info('AssetAccelDemo', `Succeeded in adding assetDownloadTask`);
  } catch (error) {
    console.error('AssetAccelDemo', `Failed to add assetDownloadTask, errCode:${error.code}, errMessage:${error.message}`);
    return;
  }
  try {
    // Pause all asset download tasks.
    await assetDownloadManager.pauseAllAssetDownloadTasks();
    console.info('AssetAccelDemo', `Succeeded in pausing allAssetDownloadTasks`);
  } catch (error) {
    console.error('AssetAccelDemo', `Failed to pause allAssetDownloadTasks, errCode:${error.code}, errMessage:${error.message}`);
    return;
  }
}
```

#### assetDownloadManager.resumeAllAssetDownloadTasks

resumeAllAssetDownloadTasks(): Promise<void>

Resumes all asset download tasks. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permission:** ohos.permission.INTERNET

**System capability:** SystemCapability.GraphicsGame.AssetAcceleration

**Since:** 5.1.0(18)

**Returns**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-graphics-accelerate).

| ID | Error Message |
| --- | --- |
| 201 | Permission verification failed. The application does not have the permission required to call the API. No Internet permission. |
| 1016600000 | The API call from an ExtensionAbility is not allowed. |
| 1016600094 | Task service ability error. |

**Example**

```
import { assetDownloadManager } from '@kit.GraphicsAccelerateKit';
import { common } from '@kit.AbilityKit';

async resumeAllAssetDownloadTasks() {
  // Construct the download task configuration information.
  let assetDownload: assetDownloadManager.AssetDownloadConfig = {
    fileName: 'fileName', // File name of an asset to be downloaded.
    url: 'url', // URL of an asset to be downloaded.
    isEssential: false, // Indicates whether the asset to be downloaded is essential.
    identifier: 'identifier', // Identifier of an asset to be downloaded.
    groupId: 'groupId' // Group ID, which is used to identify the asset version information.
  }
  let taskId: string = '';
  try {
    // Add an asset download task.
    // Pass a proper context based on the code context.
    taskId = await assetDownloadManager.addAssetDownloadTask(this.getUIContext().getHostContext() as common.Context, assetDownload);
    console.info('AssetAccelDemo', `Succeeded in adding assetDownloadTask`);
  } catch (error) {
    console.error('AssetAccelDemo', `Failed to add assetDownloadTask, errCode:${error.code}, errMessage:${error.message}`);
    return;
  }
  try {
    // Pause all asset download tasks.
    await assetDownloadManager.pauseAllAssetDownloadTasks();
    console.info('AssetAccelDemo', `Succeeded in pausing allAssetDownloadTasks`);
  } catch (error) {
    console.error('AssetAccelDemo', `Failed to pause allAssetDownloadTasks, errCode:${error.code}, errMessage:${error.message}`);
    return;
  }
  try {
    // Resume all asset download tasks.
    await assetDownloadManager.resumeAllAssetDownloadTasks();
    console.info('AssetAccelDemo', `Succeeded in resuming allAssetDownloadTasks`);
  } catch (error) {
    console.error('AssetAccelDemo', `Failed to resume allAssetDownloadTasks, errCode:${error.code}, errMessage:${error.message}`);
    return;
  }
}
```

#### assetDownloadManager.removeAllAssetDownloadTasks

removeAllAssetDownloadTasks(): Promise<void>

Removes all asset download tasks. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.GraphicsGame.AssetAcceleration

**Since:** 5.1.0(18)

**Returns**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-graphics-accelerate).

| ID | Error Message |
| --- | --- |
| 1016600094 | Task service ability error. |

**Example**

```
import { assetDownloadManager } from '@kit.GraphicsAccelerateKit';
import { common } from '@kit.AbilityKit';

async removeAllAssetDownloadTasks() {
  // Construct the download task configuration information.
  let assetDownload: assetDownloadManager.AssetDownloadConfig = {
    fileName: 'fileName', // File name of an asset to be downloaded.
    url: 'url', // URL of an asset to be downloaded.
    isEssential: false, // Indicates whether the asset to be downloaded is essential.
    identifier: 'identifier', // Identifier of an asset to be downloaded.
    groupId: 'groupId' // Group ID, which is used to identify the asset version information.
  }
  let taskId: string = '';
  try {
    // Add an asset download task.
    // Pass a proper context based on the code context.
    taskId = await assetDownloadManager.addAssetDownloadTask(this.getUIContext().getHostContext() as common.Context, assetDownload);
    console.info('AssetAccelDemo', `Succeeded in adding assetDownloadTask`);
  } catch (error) {
    console.error('AssetAccelDemo', `Failed to add assetDownloadTask, errCode:${error.code}, errMessage:${error.message}`);
    return;
  }
  try {
    // Remove all asset download tasks.
    await assetDownloadManager.removeAllAssetDownloadTasks();
    console.info('AssetAccelDemo', `Succeeded in removing allAssetDownloadTasks`);
  } catch (error) {
    console.error('AssetAccelDemo', `Failed to remove allAssetDownloadTasks, errCode:${error.code}, errMessage:${error.message}`);
    return;
  }
}
```

#### assetDownloadManager.fetchGroupAssetDownloadTasks

fetchGroupAssetDownloadTasks(groupId: string): Promise<AssetDownloadTask[]>

Obtains asset download tasks in the same group. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.GraphicsGame.AssetAcceleration

**Since:** 5.1.0(18)

**Parameters**

| **Parameter** | **Type** | Mandatory | **Description** |
| --- | --- | --- | --- |
| groupId | string | Yes | Group ID, which is used to identify the asset version information. It contains a maximum of 32 bytes. |

**Returns**

| Type | Description |
| --- | --- |
| Promise<[AssetDownloadTask[]](#assetdownloadtask)> | Promise that returns the asset download task list. |

**Error codes**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-graphics-accelerate).

| ID | Error Message |
| --- | --- |
| 401 | Parameter error. |
| 1016600002 | The task ID or group ID entered during operations such as pause, resume, and fetch does not exist. |
| 1016600094 | Task service ability error. |

**Example**

```
import { assetDownloadManager } from '@kit.GraphicsAccelerateKit';
import { common } from '@kit.AbilityKit';

async fetchGroupAssetDownloadTasks() {
  // Construct the download task configuration information.
  let assetDownload: assetDownloadManager.AssetDownloadConfig = {
    fileName: 'fileName', // File name of an asset to be downloaded.
    url: 'url', // URL of an asset to be downloaded.
    isEssential: false, // Indicates whether the asset to be downloaded is essential.
    identifier: 'identifier', // Identifier of an asset to be downloaded.
    groupId: 'groupId' // Group ID, which is used to identify the asset version information.
  }
  let taskId: string = '';
  try {
    // Add an asset download task.
    // Pass a proper context based on the code context.
    taskId = await assetDownloadManager.addAssetDownloadTask(this.getUIContext().getHostContext() as common.Context, assetDownload);
    console.info('AssetAccelDemo', `Succeeded in adding assetDownloadTask`);
  } catch (error) {
    console.error('AssetAccelDemo', `Failed to add assetDownloadTask, errCode:${error.code}, errMessage:${error.message}`);
    return;
  }
  let groupId = 'groupId';
  let downloadTaskArr: Array<assetDownloadManager.AssetDownloadTask>;
  try {
    // Obtain asset download tasks with the same group ID.
    downloadTaskArr = await assetDownloadManager.fetchGroupAssetDownloadTasks(groupId);
    console.info('AssetAccelDemo', `Succeeded in fetching groupAssetDownloadTasks`);
  } catch (error) {
    console.error('AssetAccelDemo', `Failed to fetch groupAssetDownloadTasks, errCode:${error.code}, errMessage:${error.message}`);
    return;
  }
}
```

#### assetDownloadManager.pauseGroupAssetDownloadTasks

pauseGroupAssetDownloadTasks(groupId: string): Promise<void>

Pauses asset download tasks in the same group. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permission:** ohos.permission.INTERNET

**System capability:** SystemCapability.GraphicsGame.AssetAcceleration

**Since:** 5.1.0(18)

**Parameters**

| **Parameter** | **Type** | Mandatory | **Description** |
| --- | --- | --- | --- |
| groupId | string | Yes | Group ID, which is used to identify the asset version information. It contains a maximum of 32 bytes. |

**Returns**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-graphics-accelerate).

| ID | Error Message |
| --- | --- |
| 201 | Permission verification failed. The application does not have the permission required to call the API. No Internet permission. |
| 401 | Parameter error. |
| 1016600000 | The API call from an ExtensionAbility is not allowed. |
| 1016600002 | The task ID or group ID entered during operations such as pause, resume, and fetch does not exist. |
| 1016600094 | Task service ability error. |

**Example**

```
import { assetDownloadManager } from '@kit.GraphicsAccelerateKit';
import { common } from '@kit.AbilityKit';

async pauseGroupAssetDownloadTasks() {
  // Construct the download task configuration information.
  let assetDownload: assetDownloadManager.AssetDownloadConfig = {
    fileName: 'fileName', // File name of an asset to be downloaded.
    url: 'url', // URL of an asset to be downloaded.
    isEssential: false, // Indicates whether the asset to be downloaded is essential.
    identifier: 'identifier', // Identifier of an asset to be downloaded.
    groupId: 'groupId' // Group ID, which is used to identify the asset version information.
  }
  let taskId: string = '';
  try {
    // Add an asset download task.
    // Pass a proper context based on the code context.
    taskId = await assetDownloadManager.addAssetDownloadTask(this.getUIContext().getHostContext() as common.Context, assetDownload);
    console.info('AssetAccelDemo', `Succeeded in adding assetDownloadTask`);
  } catch (error) {
    console.error('AssetAccelDemo', `Failed to add assetDownloadTask, errCode:${error.code}, errMessage:${error.message}`);
    return;
  }
  let groupId = 'groupId';
  try {
    // Pause asset download tasks with the same group ID.
    await assetDownloadManager.pauseGroupAssetDownloadTasks(groupId);
    console.info('AssetAccelDemo', `Succeeded in pausing groupAssetDownloadTasks`);
  } catch (error) {
    console.error('AssetAccelDemo', `Failed to pause groupAssetDownloadTasks, errCode:${error.code}, errMessage:${error.message}`);
    return;
  }
}
```

#### assetDownloadManager.resumeGroupAssetDownloadTasks

resumeGroupAssetDownloadTasks(groupId: string): Promise<void>

Resumes asset download tasks in the same group. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permission:** ohos.permission.INTERNET

**System capability:** SystemCapability.GraphicsGame.AssetAcceleration

**Since:** 5.1.0(18)

**Parameters**

| **Parameter** | **Type** | Mandatory | **Description** |
| --- | --- | --- | --- |
| groupId | string | Yes | Group ID, which is used to identify the asset version information. It contains a maximum of 32 bytes. |

**Returns**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-graphics-accelerate).

| ID | Error Message |
| --- | --- |
| 201 | Permission verification failed. The application does not have the permission required to call the API. No Internet permission. |
| 401 | Parameter error. |
| 1016600000 | The API call from an ExtensionAbility is not allowed. |
| 1016600002 | The task ID or group ID entered during operations such as pause, resume, and fetch does not exist. |
| 1016600094 | Task service ability error. |

**Example**

```
import { assetDownloadManager } from '@kit.GraphicsAccelerateKit';
import { common } from '@kit.AbilityKit';

async resumeGroupAssetDownloadTasks() {
  // Construct the download task configuration information.
  let assetDownload: assetDownloadManager.AssetDownloadConfig = {
    fileName: 'fileName', // File name of an asset to be downloaded.
    url: 'url', // URL of an asset to be downloaded.
    isEssential: false, // Indicates whether the asset to be downloaded is essential.
    identifier: 'identifier', // Identifier of an asset to be downloaded.
    groupId: 'groupId' // Group ID, which is used to identify the asset version information.
  }
  let taskId: string = '';
  try {
    // Add an asset download task.
    // Pass a proper context based on the code context.
    taskId = await assetDownloadManager.addAssetDownloadTask(this.getUIContext().getHostContext() as common.Context, assetDownload);
    console.info('AssetAccelDemo', `Succeeded in adding assetDownloadTask`);
  } catch (error) {
    console.error('AssetAccelDemo', `Failed to add assetDownloadTask, errCode:${error.code}, errMessage:${error.message}`);
    return;
  }
  let groupId = 'groupId';
  try {
    // Pause asset download tasks with the same group ID.
    await assetDownloadManager.pauseGroupAssetDownloadTasks(groupId);
    console.info('AssetAccelDemo', `Succeeded in pausing groupAssetDownloadTasks`);
  } catch (error) {
    console.error('AssetAccelDemo', `Failed to pause groupAssetDownloadTasks, errCode:${error.code}, errMessage:${error.message}`);
    return;
  }
  try {
    // Resume asset download tasks with the same group ID.
    await assetDownloadManager.resumeGroupAssetDownloadTasks(groupId);
    console.info('AssetAccelDemo', `Succeeded in resuming groupAssetDownloadTasks`);
  } catch (error) {
    console.error('AssetAccelDemo', `Failed to resume groupAssetDownloadTasks, errCode:${error.code}, errMessage:${error.message}`);
    return;
  }
}
```

#### assetDownloadManager.removeGroupAssetDownloadTasks

removeGroupAssetDownloadTasks(groupId: string): Promise<void>

Removes asset download tasks in the same group. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.GraphicsGame.AssetAcceleration

**Since:** 5.1.0(18)

**Parameters**

| **Parameter** | **Type** | Mandatory | **Description** |
| --- | --- | --- | --- |
| groupId | string | Yes | Group ID, which is used to identify the asset version information. It contains a maximum of 32 bytes. |

**Returns**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-graphics-accelerate).

| ID | Error Message |
| --- | --- |
| 401 | Parameter error. |
| 1016600002 | The task ID or group ID entered during operations such as pause, resume, and fetch does not exist. |
| 1016600094 | Task service ability error. |

**Example**

```
import { assetDownloadManager } from '@kit.GraphicsAccelerateKit';
import { common } from '@kit.AbilityKit';

async removeGroupAssetDownloadTasks() {
  // Construct the download task configuration information.
  let assetDownload: assetDownloadManager.AssetDownloadConfig = {
    fileName: 'fileName', // File name of an asset to be downloaded.
    url: 'url', // URL of an asset to be downloaded.
    isEssential: false, // Indicates whether the asset to be downloaded is essential.
    identifier: 'identifier', // Identifier of an asset to be downloaded.
    groupId: 'groupId' // Group ID, which is used to identify the asset version information.
  }
  let taskId: string = '';
  try {
    // Add an asset download task.
    // Pass a proper context based on the code context.
    taskId = await assetDownloadManager.addAssetDownloadTask(this.getUIContext().getHostContext() as common.Context, assetDownload);
    console.info('AssetAccelDemo', `Succeeded in adding assetDownloadTask`);
  } catch (error) {
    console.error('AssetAccelDemo', `Failed to add assetDownloadTask, errCode:${error.code}, errMessage:${error.message}`);
    return;
  }
  let groupId = 'groupId';
  try {
    // Remove asset download tasks with the same group ID.
    await assetDownloadManager.removeGroupAssetDownloadTasks(groupId);
    console.info('AssetAccelDemo', `Succeeded in removing groupAssetDownloadTasks`);
  } catch (error) {
    console.error('AssetAccelDemo', `Failed to remove groupAssetDownloadTasks, errCode:${error.code}, errMessage:${error.message}`);
    return;
  }
}
```

#### NetSpeedLevel

Enumerates the network speed limit levels.

**Model restriction:** APIs of this module can be used only in the stage model.

**System capability:** SystemCapability.GraphicsGame.AssetAcceleration

**Since:** 5.1.0(18)

| Name | Value | Description |
| --- | --- | --- |
| NO_LIMIT | 0 | No speed limit. |
| LIMIT_MEDIUM | 1 | Speed limit at the medium level. |
| LIMIT_LOW | 2 | Speed limit at the low level. |

#### assetDownloadManager.limitDownloadTaskSpeed

limitDownloadTaskSpeed(taskIds: string[], speedLimit: NetSpeedLevel): Promise<void>

Limits the download speed of asset download tasks. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permission:** ohos.permission.INTERNET

**System capability:** SystemCapability.GraphicsGame.AssetAcceleration

**Since:** 5.1.0(18)

**Parameters**

| **Parameter** | **Type** | Mandatory | **Description** |
| --- | --- | --- | --- |
| taskIds | string[] | Yes | Task ID list. |
| speedLimit | [NetSpeedLevel](#netspeedlevel) | Yes | Network speed limit level. |

**Returns**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-graphics-accelerate).

| ID | Error Message |
| --- | --- |
| 201 | Permission verification failed. The application does not have the permission required to call the API. No Internet permission. |
| 401 | Parameter error. |
| 1016600094 | Task service ability error. |

**Example**

```
import { assetDownloadManager } from '@kit.GraphicsAccelerateKit';
import { common } from '@kit.AbilityKit';

async limitDownloadTaskSpeed() {
  // Construct the download task configuration information.
  let assetDownload: assetDownloadManager.AssetDownloadConfig = {
    fileName: 'fileName', // File name of an asset to be downloaded.
    url: 'url', // URL of an asset to be downloaded.
    isEssential: false, // Indicates whether the asset to be downloaded is essential.
    identifier: 'identifier', // Identifier of an asset to be downloaded.
    groupId: 'groupId' // Group ID, which is used to identify the asset version information.
  }
  let taskId: string = '';
  try {
    // Add an asset download task.
    // Pass a proper context based on the code context.
    taskId = await assetDownloadManager.addAssetDownloadTask(this.getUIContext().getHostContext() as common.Context, assetDownload);
    console.info('AssetAccelDemo', `Succeeded in adding assetDownloadTask`);
  } catch (error) {
    console.error('AssetAccelDemo', `Failed to add assetDownloadTask, errCode:${error.code}, errMessage:${error.message}`);
    return;
  }
  try {
    const taskIds: string[] = [taskId];
    // Limit the download speed of asset download tasks.
    assetDownloadManager.limitDownloadTaskSpeed(taskIds, assetDownloadManager.NetSpeedLevel.LIMIT_MEDIUM);
    console.info('AssetAccelDemo', `Succeeded in limiting downloadTaskSpeed`);
  } catch (error) {
    console.error('AssetAccelDemo', `Failed to limit downloadTaskSpeed, errCode:${error.code}, errMessage:${error.message}`);
    return;
  }
}
```

#### AppDownloadStatus

Enumerates asset download statuses in the app's downloader.

**Model restriction:** APIs of this module can be used only in the stage model.

**System capability:** SystemCapability.GraphicsGame.AssetAcceleration

**Since:** 5.1.1(19)

| Name | Value | Description |
| --- | --- | --- |
| IN_PROGRESS | 0 | Downloading. |
| FINISH | 1 | Download completed. |

#### ResourceType

Describes the asset type, which affects the content of download completion notifications.

**Model restriction:** APIs of this module can be used only in the stage model.

**System capability:** SystemCapability.GraphicsGame.AssetAcceleration

**Since:** 6.1.0(23)

| Name | Value | Description |
| --- | --- | --- |
| RELEASED | 0 | Released assets, that is, assets that have been released publicly. After the download is complete, the notification panel displays "{App bundle name} asset downloaded via WLAN. Size: {Asset size}." |
| PRE_RELEASE | 1 | Pre-release assets, that is, assets that have not been released publicly. After the download is complete, the notification panel displays "{App bundle name} asset pre-downloaded via WLAN." |

#### AppDownloadProgress

Describes the asset download progress information in the app's downloader.

**Model restriction:** APIs of this module can be used only in the stage model.

**System capability:** SystemCapability.GraphicsGame.AssetAcceleration

**Since:** 5.1.1(19)

| **Name** | **Type** | Read-Only | Optional | **Description** |
| --- | --- | --- | --- | --- |
| totalBytesWritten | number | No | No | Total size of downloaded assets, in bytes. The value must be greater than or equal to 0. The default value is **0**. |
| totalExpectedBytes | number | No | No | Total size of assets to be downloaded, in bytes. The value must be greater than or equal to 0. If an invalid value is passed, the value **0** will be used. The default value is **0**. |
| totalFiles | number | No | No | Total number of asset files. The value must be greater than or equal to 0. If an invalid value is passed, the value **0** will be used. The default value is **0**. |
| successCount | number | No | No | Number of files that have been successfully downloaded. The value must be greater than or equal to 0. If an invalid value is passed, the value **0** will be used. The default value is **0**. |
| failureCount | number | No | No | Number of files that fail to be downloaded. The value must be greater than or equal to 0. If an invalid value is passed, the value **0** will be used. The default value is **0**. |
| status | [AppDownloadStatus](#appdownloadstatus) | No | No | Download status in the app's downloader. |
| resourceType | [ResourceType](#resourcetype) | No | Yes | Type of an asset being downloaded in the background. The asset type determines the content of background download notifications. The default value is **RELEASED**. **Since:** 6.1.0(23) |
| resourceVersion | string | No | Yes | Version identifier of the asset being downloaded. The value contains a maximum of 128 bytes. The default value is an empty string. **Since:** 26.0.0 |

#### assetDownloadManager.reportDownloadProgress

reportDownloadProgress(progressInfo: AppDownloadProgress): void

Reports the asset download progress information synchronized from the app's downloader.

**Model restriction:** APIs of this module can be used only in the stage model.

**System capability:** SystemCapability.GraphicsGame.AssetAcceleration

**Since:** 5.1.1(19)

**Parameters**

| **Parameter** | **Type** | **Mandatory** | **Description** |
| --- | --- | --- | --- |
| progressInfo | [AppDownloadProgress](#appdownloadprogress) | Yes | Download progress information in the app's downloader. |

**Error codes**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-graphics-accelerate).

| ID | Error Message |
| --- | --- |
| 1016600094 | Task service ability error. |
| 1016600401 | Parameter error. |

**Example**

```
import { assetDownloadManager } from '@kit.GraphicsAccelerateKit';
import { deviceInfo } from '@kit.BasicServicesKit';

try {
  let progressInfo: assetDownloadManager.AppDownloadProgress = {
    totalBytesWritten: 0,
    totalExpectedBytes: 0,
    totalFiles: 0,
    successCount: 0,
    failureCount: 0,
    status:assetDownloadManager.AppDownloadStatus.IN_PROGRESS
  }
  // Check whether the current HarmonyOS SDK version is 6.1.0(23) or later.
  if (deviceInfo.sdkApiVersion >= 23) {
    progressInfo.resourceType = assetDownloadManager.ResourceType.RELEASED
  }
  assetDownloadManager.reportDownloadProgress(progressInfo);
  console.info('AssetAccelDemo', `Succeeded in reporting downloadProgress`);
} catch (error) {
  console.error('AssetAccelDemo', `Failed to report downloadProgress, errCode:${error.code}, errMessage:${error.message}`);
}
```

#### assetDownloadManager.isAssetDownloadSupported

isAssetDownloadSupported(): Promise<boolean>

Checks whether the user's current device supports asset download. This API uses a promise to return the result.

**Model restriction:** APIs of this module can be used only in the stage model.

**System capability:** SystemCapability.GraphicsGame.AssetAcceleration

**Since:** 26.0.0

**Returns**

| Type | Description |
| --- | --- |
| Promise<boolean> | Promise used to return whether the asset download capability is supported. **false**: no **true**: yes |

**Error codes**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-graphics-accelerate).

| ID | Error Message |
| --- | --- |
| 1016600094 | Task service ability error. |

**Example**

```
import { assetDownloadManager } from '@kit.GraphicsAccelerateKit';
import { deviceInfo } from '@kit.BasicServicesKit';

async IsAssetDownloadSupported() {
  // Check whether the current HarmonyOS SDK version is 26.0.0 or later.
  if (deviceInfo.sdkApiVersion >= 26) {
    try {
      const supportResult: boolean = await assetDownloadManager.isAssetDownloadSupported();
      console.info('AssetAccelDemo', 'Succeeded in testing isAssetDownloadSupported');
      if (supportResult) {
        // The user's current device supports asset download.
        console.info('AssetAccelDemo', 'The device supports assetDownload');
      } else {
        // The user's current device does not support asset download.
        console.info('AssetAccelDemo', 'The device does not support assetDownload');
      }
    } catch (error) {
      console.error('AssetAccelDemo', `Failed to test isAssetDownloadSupported, errCode:${error.code}, errMessage:${error.message}`);
    }
  }
}
```

#### assetDownloadManager.isSupportDownloadSwitchSetting

isSupportDownloadSwitchSetting(): Promise<boolean>

Checks whether the background download switch of an asset can be set and queried. This API uses a promise to return the result.

**Model restriction:** APIs of this module can be used only in the stage model.

**System capability:** SystemCapability.GraphicsGame.AssetAcceleration

**Since:** 26.0.1

**Returns**

| Type | Description |
| --- | --- |
| Promise<boolean> | Promise that returns whether the capability of setting and querying the background download switch status of the asset is supported. **true**: yes **false**: no |

**Error codes**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-graphics-accelerate).

| ID | Error Message |
| --- | --- |
| 1016600094 | Task service ability error. |

**Example**

```
import { assetDownloadManager } from '@kit.GraphicsAccelerateKit';

async IsSupportDownloadSwitchSetting() {
  try {
    const supportResult: boolean = await assetDownloadManager.isSupportDownloadSwitchSetting();
    console.info('AssetAccelDemo', 'Succeeded in testing isSupportDownloadSwitchSetting');
    if (supportResult) {
      // The capability of setting and querying the background download switch status of the asset is supported.
      console.info('AssetAccelDemo', 'The device supports download switch setting');
    } else {
      // The capability of setting and querying the background download switch status of the asset is not supported.
      console.info('AssetAccelDemo', 'The device does not support download switch setting');
    }
  } catch (error) {
    console.error('AssetAccelDemo', `Failed to test isSupportDownloadSwitchSetting, errCode:${error.code}, errMessage:${error.message}`);
  }
}
```

#### assetDownloadManager.queryDownloadSwitchEnabled

queryDownloadSwitchEnabled(): Promise<boolean>

Checks whether the background download switch of the current game asset is enabled. This API uses a promise to return the result.

**Model restriction:** APIs of this module can be used only in the stage model.

**System capability:** SystemCapability.GraphicsGame.AssetAcceleration

**Since:** 26.0.1

**Returns**

| Type | Description |
| --- | --- |
| Promise<boolean> | Promise that returns whether the background download switch of the current game asset is enabled. **true**: yes **false**: no |

**Error codes**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-graphics-accelerate).

| ID | Error Message |
| --- | --- |
| 1016600094 | Task service ability error. |

**Example**

```
import { assetDownloadManager } from '@kit.GraphicsAccelerateKit';

async QueryDownloadSwitchEnabled() {
  try {
    const enabled: boolean = await assetDownloadManager.queryDownloadSwitchEnabled();
    console.info('AssetAccelDemo', 'Succeeded in querying download switch enabled');
    if (enabled) {
      // The background download switch of the current game asset is enabled.
      console.info('AssetAccelDemo', 'Download switch is enabled');
    } else {
      // The background download switch of the current game asset is disabled.
      console.info('AssetAccelDemo', 'Download switch is disabled');
    }
  } catch (error) {
    console.error('AssetAccelDemo', `Failed to query download switch enabled, errCode:${error.code}, errMessage:${error.message}`);
  }
}
```

#### assetDownloadManager.setDownloadSwitchEnabled

setDownloadSwitchEnabled(status: boolean): Promise<boolean>

Sets whether the background download switch of the current game asset is enabled. This API uses a promise to return the result.

**Model restriction:** APIs of this module can be used only in the stage model.

**System capability:** SystemCapability.GraphicsGame.AssetAcceleration

**Since:** 26.0.1

**Parameters**

| **Parameter** | **Type** | Mandatory | **Description** |
| --- | --- | --- | --- |
| status | boolean | Yes | Switch status to be set. **true**: enabled **false**: disabled |

**Returns**

| Type | Description |
| --- | --- |
| Promise<boolean> | Promise that returns the switch status setting result. **true**: success **false**: failure |

**Error codes**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-graphics-accelerate).

| ID | Error Message |
| --- | --- |
| 1016600094 | Task service ability error. |

**Example**

```
import { assetDownloadManager } from '@kit.GraphicsAccelerateKit';

async SetDownloadSwitchEnabled() {
  try {
    const result: boolean = await assetDownloadManager.setDownloadSwitchEnabled(true);
    console.info('AssetAccelDemo', 'Succeeded in setting download switch enabled');
    if (result) {
      // The background download switch of the asset is set successfully.
      console.info('AssetAccelDemo', 'Download switch is set successfully');
    } else {
      // Failed to set the background download switch of the asset.
      console.info('AssetAccelDemo', 'Download switch is set failed');
    }
  } catch (error) {
    console.error('AssetAccelDemo', `Failed to set download switch enabled, errCode:${error.code}, errMessage:${error.message}`);
  }
}
```

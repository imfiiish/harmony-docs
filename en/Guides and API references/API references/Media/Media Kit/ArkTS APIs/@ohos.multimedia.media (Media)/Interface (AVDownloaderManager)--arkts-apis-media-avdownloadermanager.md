---
title: "Interface (AVDownloaderManager)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avdownloadermanager
fileName: arkts-apis-media-avdownloadermanager
lang: en
section: "Guides and API references > API references > Media > Media Kit > ArkTS APIs > @ohos.multimedia.media (Media)"
updated: "2026-12-02 11:54:04"
---
# Interface (AVDownloaderManager)

This module provides APIs for managing offline download tasks of media resources, including creating, pausing, resuming, and removing download tasks, as well as listening for download status and progress change events. This module is applicable to scenarios where streaming media resources need to be cached offline in an app and played without network access. It helps users save traffic and improves media playback experience in poor network connection or offline scenarios. You can call [createAVDownloaderManager()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-f#mediacreateavdownloadermanager) to create an instance.

- The initial APIs of this interface are supported since API version 26.0.0.
- The cache path of an offline download task is system-assigned and cannot be customized by developers.
- This cache path corresponds to the cache directory of the application. It may be cleared by the system due to quota exceeded, insufficient system space, or user operations. For details about the clearing mechanism, see "Table 1 Detailed description of application file paths" in Application File Directory and Application File Path. It is recommended that developers move the cached data to the persistent directory of the application in a timely manner after the download task is completed, for ease of management.

#### Modules to Import

```
import { media } from '@kit.MediaKit';
```

#### allowsCellularAccess

allowsCellularAccess(value: boolean): void

Sets whether download is allowed on a cellular network. By default, download is allowed only over Wi-Fi. If download is not allowed on a cellular network but the current network is a cellular network, the download task will be paused and resumed when Wi-Fi is available.

**Since:** 26.0.0

**Model restriction:** This API can be used only in the stage model.

**System capability**: SystemCapability.Multimedia.Media.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | boolean | Yes | Whether download is allowed on a cellular network. - **true**: allowed. - **false**: not allowed (default). |

**Example**

```
async function test() {
  let downloaderManager: media.AVDownloaderManager = await media.createAVDownloaderManager();
  downloaderManager.allowsCellularAccess(true);
}
```

#### setRequestTimeout

setRequestTimeout(timeout: number): void

Sets the network timeout interval for an HTTP request. If the timeout interval is reached, the download task will fail.

**Since:** 26.0.0

**Model restriction:** This API can be used only in the stage model.

**System capability**: SystemCapability.Multimedia.Media.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| timeout | number | Yes | Timeout interval, in milliseconds. The value must be an integer. - If the value is greater than 0, it indicates the timeout interval. The value range is (0, +∞). - If the value is less than or equal to 0, there is no timeout limit. You are advised to set a proper timeout interval based on the service scenario to prevent tasks from being suspended for a long time. - If this parameter is not specified, the default timeout interval of 60,000 milliseconds is used. |

**Example**

```
async function test() {
  let downloaderManager: media.AVDownloaderManager = await media.createAVDownloaderManager();
  downloaderManager.setRequestTimeout(30000);
}
```

#### addAVDownloadTask

addAVDownloadTask(source: MediaSource): string

Creates an offline download task based on the media source. By default, download tasks are performed only over Wi-Fi. To perform download tasks on the cellular network, set **allowsCellularAccess** to **true**.

The cache path of a download task is automatically allocated by the system and cannot be specified. To obtain the cache path, call [getTaskCacheDirectory](#gettaskcachedirectory) after the task is created.

**Since:** 26.0.0

**Model restriction:** This API can be used only in the stage model.

**System capability**: SystemCapability.Multimedia.Media.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| source | [MediaSource](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-mediasource) | Yes | Media resource, which must contain at least the resource URL. The value cannot be null. |

**Return value**

| Type | Description |
| --- | --- |
| string | ID of the offline download task that is successfully added. |

**Example**

```
async function test() {
  let downloaderManager: media.AVDownloaderManager = await media.createAVDownloaderManager();
  let headers: Record<string, string> = {'User-Agent' : 'MyApp/1.0'};
  let mediaSource: media.MediaSource = media.createMediaSourceWithUrl('http://example.com/video.mp4', headers);
  let taskId: string = downloaderManager.addAVDownloadTask(mediaSource);
  console.info(`Succeeded in adding download task, taskId: ${taskId}`);
}
```

#### removeDownloadTask

removeDownloadTask(taskId?: string): void

Removes an offline download task from the offline download manager. After the task is removed, the download will stop and the task will be deleted from the manager.

**Since:** 26.0.0

**Model restriction:** This API can be used only in the stage model.

**System capability**: SystemCapability.Multimedia.Media.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| taskId | string | No | ID of the offline download task to remove. By default, if this parameter is not specified, all offline download tasks are removed. |

**Error codes**

For details about the error codes, see [Media Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-media).

| ID | Error Message |
| --- | --- |
| 5400108 | If the specified ID is not in the offline download task manager. |

**Example**

```
async function test() {
  let downloaderManager: media.AVDownloaderManager = await media.createAVDownloaderManager();
  let headers: Record<string, string> = {'User-Agent' : 'MyApp/1.0'};
  let mediaSource: media.MediaSource = media.createMediaSourceWithUrl('http://example.com/video.mp4', headers);
  let taskId: string = downloaderManager.addAVDownloadTask(mediaSource);
  downloaderManager.removeDownloadTask(taskId);
}
```

#### pauseDownloadTask

pauseDownloadTask(taskId?: string): void

Pauses a specified offline download task. The downloaded data will be retained. After the task is resumed, the download can continue from the breakpoint. The task must be in the downloading state. Otherwise, error code 5400102 will be returned. If no task ID is specified, all offline download tasks are paused. A paused task can be resumed using **resumeDownloadTask**.

**Since:** 26.0.0

**Model restriction:** This API can be used only in the stage model.

**System capability**: SystemCapability.Multimedia.Media.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| taskId | string | No | ID of the offline download task to pause. By default, if this parameter is not specified, all download tasks are paused. |

**Error codes**

For details about the error codes, see [Media Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-media).

| ID | Error Message |
| --- | --- |
| 5400108 | If the specified ID is not in the offline download task manager. |
| 5400102 | Operation not allowed. |

**Example**

```
async function test() {
  let downloaderManager: media.AVDownloaderManager = await media.createAVDownloaderManager();
  let headers: Record<string, string> = {'User-Agent' : 'MyApp/1.0'};
  let mediaSource: media.MediaSource = media.createMediaSourceWithUrl('http://example.com/video.mp4', headers);
  let taskId: string = downloaderManager.addAVDownloadTask(mediaSource);
  downloaderManager.pauseDownloadTask(taskId);
}
```

#### resumeDownloadTask

resumeDownloadTask(taskId?: string): void

Resumes a specified offline download task from the breakpoint where the task was paused last time. The task must be in the paused state. Otherwise, error code 5400102 will be returned. If no task ID is specified, all paused offline download tasks are resumed.

**Since:** 26.0.0

**Model restriction:** This API can be used only in the stage model.

**System capability**: SystemCapability.Multimedia.Media.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| taskId | string | No | ID of the offline download task to resume. The task must be in the paused state. By default, if this parameter is not specified, all paused offline download tasks are resumed. |

**Error codes**

For details about the error codes, see [Media Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-media).

| ID | Error Message |
| --- | --- |
| 5400108 | If the specified ID is not in the offline download task manager. |
| 5400102 | Operation not allowed. |

**Example**

```
async function test() {
  let downloaderManager: media.AVDownloaderManager = await media.createAVDownloaderManager();
  let headers: Record<string, string> = {'User-Agent' : 'MyApp/1.0'};
  let mediaSource: media.MediaSource = media.createMediaSourceWithUrl('http://example.com/video.mp4', headers);
  let taskId: string = downloaderManager.addAVDownloadTask(mediaSource);
  downloaderManager.pauseDownloadTask(taskId);
  downloaderManager.resumeDownloadTask(taskId);
}
```

#### getDownloadTasks

getDownloadTasks(): Array<string>

Obtains all offline download tasks in the offline download manager.

**Since:** 26.0.0

**Model restriction:** This API can be used only in the stage model.

**System capability**: SystemCapability.Multimedia.Media.Core

**Return value**

| Type | Description |
| --- | --- |
| Array<string> | If tasks exist in the task manager, an array of the task IDs is returned. Otherwise, an empty array is returned. |

**Example**

```
async function test() {
  let downloaderManager: media.AVDownloaderManager = await media.createAVDownloaderManager();
  let headers: Record<string, string> = {'User-Agent' : 'MyApp/1.0'};
  let mediaSource: media.MediaSource = media.createMediaSourceWithUrl('http://example.com/video.mp4', headers);
  let taskId: string = downloaderManager.addAVDownloadTask(mediaSource);
  let tasks: Array<string> = downloaderManager.getDownloadTasks();
  console.info(`Download tasks: ${tasks}`);
}
```

#### getTaskCacheDirectory

getTaskCacheDirectory(taskId: string): string

Obtains the cache directory of a specified offline download task.

- The returned cache path is the system-assigned cache directory. It may be cleared by the system due to quota exceeded, insufficient system space, or user operations. For details about the clearing mechanism, see "Table 1 Detailed description of application file paths" in Application File Directory and Application File Path.
- It is recommended that developers move the cached data to the persistent directory of the application in a timely manner after the download task is completed, for ease of management.
- The data move operation should be performed after the download task is completed. Do not move or modify the cached data during the download; otherwise, the download task may become abnormal.

**Since:** 26.0.0

**Model restriction:** This API can be used only in the stage model.

**System capability**: SystemCapability.Multimedia.Media.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| taskId | string | Yes | ID of the offline download task whose cache directory is to be queried. The value must be the ID of an existing task in the current manager. |

**Return value**

| Type | Description |
| --- | --- |
| string | Path of the cache directory of the offline download task on the disk. |

**Error codes**

For details about the error codes, see [Media Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-media).

| ID | Error Message |
| --- | --- |
| 5400108 | If the specified ID is not in the manager, an error is returned. |

**Example**

```
async function test() {
  let downloaderManager: media.AVDownloaderManager = await media.createAVDownloaderManager();
  let headers: Record<string, string> = {'User-Agent' : 'MyApp/1.0'};
  let mediaSource: media.MediaSource = media.createMediaSourceWithUrl('http://example.com/video.mp4', headers);
  let taskId: string = downloaderManager.addAVDownloadTask(mediaSource);
  let cacheDir: string = downloaderManager.getTaskCacheDirectory(taskId);
  console.info(`Task cache directory: ${cacheDir}`);
}
```

#### getTaskStatus

getTaskStatus(taskId: string): AVDownloadTaskState

Obtains the status of a specified offline download task. For details about the status types, see [AVDownloadTaskState](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-t#avdownloadtaskstate).

**Since:** 26.0.0

**Model restriction:** This API can be used only in the stage model.

**System capability**: SystemCapability.Multimedia.Media.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| taskId | string | Yes | ID of the offline download task whose status is to be queried. The value must be the ID of an existing task in the current manager. |

**Return value**

| Type | Description |
| --- | --- |
| [AVDownloadTaskState](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-t#avdownloadtaskstate) | Download status of the specified task. |

**Error codes**

For details about the error codes, see [Media Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-media).

| ID | Error Message |
| --- | --- |
| 5400108 | If the specified ID is not in the manager, an error is returned. |

**Example**

```
async function test() {
  let downloaderManager: media.AVDownloaderManager = await media.createAVDownloaderManager();
  let headers: Record<string, string> = {'User-Agent' : 'MyApp/1.0'};
  let mediaSource: media.MediaSource = media.createMediaSourceWithUrl('http://example.com/video.mp4', headers);
  let taskId: string = downloaderManager.addAVDownloadTask(mediaSource);
  let status: media.AVDownloadTaskState = downloaderManager.getTaskStatus(taskId);
  console.info(`Task status: ${status}`);
}
```

#### getTaskProgress

getTaskProgress(taskId: string): number

Obtains the download progress of a specified offline download task.

**Since:** 26.0.0

**Model restriction:** This API can be used only in the stage model.

**System capability**: SystemCapability.Multimedia.Media.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| taskId | string | Yes | ID of the offline download task whose progress is to be queried. The value must be the ID of an existing task in the current manager. |

**Return value**

| Type | Description |
| --- | --- |
| number | Download progress percentage. - Value range: [0.0, 1.0] - If the return value is **-1**, the resource size is unknown. |

**Error codes**

For details about the error codes, see [Media Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-media).

| ID | Error Message |
| --- | --- |
| 5400108 | If the specified ID is not in the manager, an error is returned. |

**Example**

```
async function test() {
  let downloaderManager: media.AVDownloaderManager = await media.createAVDownloaderManager();
  let headers: Record<string, string> = {'User-Agent' : 'MyApp/1.0'};
  let mediaSource: media.MediaSource = media.createMediaSourceWithUrl('http://example.com/video.mp4', headers);
  let taskId: string = downloaderManager.addAVDownloadTask(mediaSource);
  let progress: number = downloaderManager.getTaskProgress(taskId);
  console.info(`Task progress: ${progress}`);
}
```

#### onStatusChange

onStatusChange(callback: OnAVDownloadTaskStateHandle): void

Registers a listener for the status change event of an offline download task.

**Since:** 26.0.0

**Model restriction:** This API can be used only in the stage model.

**System capability**: SystemCapability.Multimedia.Media.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callback | [OnAVDownloadTaskStateHandle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-t#onavdownloadtaskstatehandle) | Yes | Callback for status changes, which is implemented by the app. The first parameter indicates the ID of the task whose status changes, and the second parameter indicates the new status of the task. |

**Example**

```
async function test() {
  let downloaderManager: media.AVDownloaderManager = await media.createAVDownloaderManager();
  downloaderManager.onStatusChange((taskId: string, state: media.AVDownloadTaskState) => {
    console.info(`Task status changed, taskId: ${taskId}, state: ${state}`);
  });
}
```

#### onProgressChange

onProgressChange(callback: OnAVDownloadProgressChangeHandle): void

Registers a listener for the progress change event of an offline download task. This event is triggered when the download progress changes by more than 1% compared to the last time and the interval since the last triggering exceeds 500 ms.

**Since:** 26.0.0

**Model restriction:** This API can be used only in the stage model.

**System capability**: SystemCapability.Multimedia.Media.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callback | [OnAVDownloadProgressChangeHandle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-t#onavdownloadprogresschangehandle) | Yes | Callback for progress changes, which is implemented by the app. The first parameter indicates the download task ID, and the second parameter indicates the download progress. The value can be **-1** or a number within the range of [0.0, 1.0]. The value **-1** indicates that the resource size is unknown. |

**Example**

```
async function test() {
  let downloaderManager: media.AVDownloaderManager = await media.createAVDownloaderManager();
  downloaderManager.onProgressChange((taskId: string, progress: number) => {
    console.info(`Task progress changed, taskId: ${taskId}, progress: ${progress}`);
  });
}
```

#### offStatusChange

offStatusChange(callback?: OnAVDownloadTaskStateHandle): void

Unregisters the listener for the status change event of an offline download task.

**Since:** 26.0.0

**Model restriction:** This API can be used only in the stage model.

**System capability**: SystemCapability.Multimedia.Media.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callback | [OnAVDownloadTaskStateHandle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-t#onavdownloadtaskstatehandle) | No | Callback for status changes, which must be registered using **onStatusChange**. By default, if this parameter is not specified, all callbacks for the event are unregistered. |

**Example**

```
async function test() {
  let downloaderManager: media.AVDownloaderManager = await media.createAVDownloaderManager();
  downloaderManager.offStatusChange();
}
```

#### offProgressChange

offProgressChange(callback?: OnAVDownloadProgressChangeHandle): void

Unregisters the listener for the progress change event of an offline download task.

**Since:** 26.0.0

**Model restriction:** This API can be used only in the stage model.

**System capability**: SystemCapability.Multimedia.Media.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callback | [OnAVDownloadProgressChangeHandle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-t#onavdownloadprogresschangehandle) | No | Callback for progress changes, which must be registered using **onProgressChange**. By default, if this parameter is not specified, all callbacks for the event are unregistered. |

**Example**

```
async function test() {
  let downloaderManager: media.AVDownloaderManager = await media.createAVDownloaderManager();
  downloaderManager.offProgressChange();
}
```

#### release

release(): void

Releases the resources used by the **AVDownloaderManager** instance. After this method is called, all download tasks will be stopped and removed, and the instance cannot be used to manage download tasks anymore.

**Since:** 26.0.0

**Model restriction:** This API can be used only in the stage model.

**System capability**: SystemCapability.Multimedia.Media.Core

**Example**

```
async function test() {
  let downloaderManager: media.AVDownloaderManager = await media.createAVDownloaderManager();
  downloaderManager.release();
}
```

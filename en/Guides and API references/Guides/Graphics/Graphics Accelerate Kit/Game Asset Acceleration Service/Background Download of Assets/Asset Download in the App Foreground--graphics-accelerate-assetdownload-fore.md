---
title: "Asset Download in the App Foreground"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/graphics-accelerate-assetdownload-fore
fileName: graphics-accelerate-assetdownload-fore
lang: en
section: "Guides and API references > Guides > Graphics > Graphics Accelerate Kit > Game Asset Acceleration Service > Background Download of Assets"
updated: "2026-12-02 11:47:18"
---
# Asset Download in the App Foreground

After being launched, the game app itself can create and manage asset download tasks.

#### Service Process

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/86/v3/oH6VzZLhRIuDWikjagunFA/en-us_image_0000002800110226.png?HW-CC-KV=V1&HW-CC-Date=20261205T130453Z&HW-CC-Expire=31536000000&HW-CC-Sign=BB4A39E98AA47A325C01173E7B1CE3B70B7A019B8A6DC2BCEC7C044223267774)

1. A user launches the game app.
2. The game calls the [fetchManifestUrl](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/graphics-accelerate-assetdownloadmanager#assetdownloadmanagerfetchmanifesturl) method to obtain the **manifestUrl** asset list from the game asset acceleration service.
3. The game obtains a download task list based on **manifestUrl**. If **manifestUrl** is not empty, the game obtains the download task list from a Huawei CDN. If **manifestUrl** is empty, the game obtains the download task list from a third-party CDN.
4. The game subscribes to download progress and status events from the game asset acceleration service. The game calls the [on('progress')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/graphics-accelerate-assetdownloadmanager#assetdownloadmanageronprogress) method to listen to the asset download progress. The game calls the [on('pause')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/graphics-accelerate-assetdownloadmanager#assetdownloadmanageronpause) method to listen to whether the download task is paused. The game calls the [on('complete')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/graphics-accelerate-assetdownloadmanager#assetdownloadmanageroncomplete) method to listen to whether the asset is successfully downloaded. The game calls the [on('fail')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/graphics-accelerate-assetdownloadmanager#assetdownloadmanageronfail) method to listen to whether the download task fails.
5. The game calls the [addAssetDownloadTask](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/graphics-accelerate-assetdownloadmanager#assetdownloadmanageraddassetdownloadtask) method to add an asset download task in the **manifestUrl** list.
6. The game asset acceleration service downloads assets one by one based on the download task list.
7. Each time a download task is complete, the game asset acceleration service notifies the game of the download progress and status of this task.
8. When receiving [DownloadCompletedInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/graphics-accelerate-assetdownloadmanager#downloadcompletedinfo) from the [on('complete')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/graphics-accelerate-assetdownloadmanager#assetdownloadmanageroncomplete) method, which indicates that the download is successful, the game can perform operations on the asset files (such as transferring or decompressing the files) in the download path. When receiving [DownloadFailedInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/graphics-accelerate-assetdownloadmanager#downloadfailedinfo) from the [on('fail')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/graphics-accelerate-assetdownloadmanager#assetdownloadmanageronfail) method, which indicates that the download task fails, the game can implement the processing logic based on [DownloadFault](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/graphics-accelerate-assetdownloadmanager#downloadfault). When receiving [AssetDownloadTask](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/graphics-accelerate-assetdownloadmanager#assetdownloadtask) from the [on('pause')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/graphics-accelerate-assetdownloadmanager#assetdownloadmanageronpause) method, which indicates that the download task is paused, the game can call the [resumeAssetDownloadTask](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/graphics-accelerate-assetdownloadmanager#assetdownloadmanagerresumeassetdownloadtask) method with the task ID to resume the paused download task.
9. The game unsubscribes from download progress and status events from the game asset acceleration service. The game calls the [off('progress')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/graphics-accelerate-assetdownloadmanager#assetdownloadmanageroffprogress) method to cancel listening to the asset download progress. The game calls the [off('pause')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/graphics-accelerate-assetdownloadmanager#assetdownloadmanageroffpause) method to cancel listening to the download task pause event. The game calls the [off('complete')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/graphics-accelerate-assetdownloadmanager#assetdownloadmanageroffcomplete) method to cancel listening to the asset download success event. The game calls the [off('fail')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/graphics-accelerate-assetdownloadmanager#assetdownloadmanagerofffail) method to cancel listening to the asset download failure event.

#### API Description

For details about the APIs, see [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/graphics-accelerate-assetdownloadmanager).

| API | Description |
| --- | --- |
| [fetchManifestUrl](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/graphics-accelerate-assetdownloadmanager#assetdownloadmanagerfetchmanifesturl)(): Promise<string> | Obtains the list of assets to be downloaded. This API returns the result asynchronously through a promise. |
| [on](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/graphics-accelerate-assetdownloadmanager#assetdownloadmanageronprogress)(type: 'progress', callback: Callback<DownloadProgressInfo[]>): void | Subscribes to download progress events. This API uses an asynchronous callback to return the result. |
| [on](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/graphics-accelerate-assetdownloadmanager#assetdownloadmanageronpause)(type: 'pause', callback: Callback<AssetDownloadTask>): void | Subscribes to download pause events. This API uses an asynchronous callback to return the result. |
| [on](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/graphics-accelerate-assetdownloadmanager#assetdownloadmanageroncomplete)(type: 'complete', callback: Callback<DownloadCompletedInfo>): void | Subscribes to download success events. This API uses an asynchronous callback to return the result. |
| [on](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/graphics-accelerate-assetdownloadmanager#assetdownloadmanageronfail)(type: 'fail', callback: Callback<DownloadFailedInfo>): void | Subscribes to download failure events. This API uses an asynchronous callback to return the result. |
| [addAssetDownloadTask](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/graphics-accelerate-assetdownloadmanager#assetdownloadmanageraddassetdownloadtask)(context: common.BaseContext, downloadConfig: AssetDownloadConfig): Promise<string> | Adds an asset download task. This API returns the result asynchronously through a promise. |
| [off](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/graphics-accelerate-assetdownloadmanager#assetdownloadmanageroffprogress)(type: 'progress', callback?: Callback<DownloadProgressInfo[]>): void | Unsubscribes from download progress events. This API uses an asynchronous callback to return the result. |
| [off](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/graphics-accelerate-assetdownloadmanager#assetdownloadmanageroffpause)(type: 'pause', callback?: Callback<AssetDownloadTask>): void | Unsubscribes from download pause events. This API uses an asynchronous callback to return the result. |
| [off](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/graphics-accelerate-assetdownloadmanager#assetdownloadmanageroffcomplete)(type: 'complete', callback?: Callback<DownloadCompletedInfo>): void | Unsubscribes from download success events. This API uses an asynchronous callback to return the result. |
| [off](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/graphics-accelerate-assetdownloadmanager#assetdownloadmanagerofffail)(type: 'fail', callback?: Callback<DownloadFailedInfo>): void | Unsubscribes from download failure events. This API uses an asynchronous callback to return the result. |

#### Development Procedure

1. Import the module information.
  Import the **assetDownloadManager** module.
  ```
  import { assetDownloadManager } from '@kit.GraphicsAccelerateKit';
  import { common } from '@kit.AbilityKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  ```
2. Implement the function of downloading assets in the app foreground.
  1. A game calls the [fetchManifestUrl](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/graphics-accelerate-assetdownloadmanager#assetdownloadmanagerfetchmanifesturl) method to obtain the **manifestUrl** asset list and obtain the asset download task list based on the **manifestUrl**. If **manifestUrl** is not empty, the game obtains the download task list from a Huawei CDN. If **manifestUrl** is empty, the game obtains the download task list from a third-party CDN.
    ```
    async fetchManifestUrl() {
      let manifestUrl : string = '';
      try {
        manifestUrl = await assetDownloadManager.fetchManifestUrl();
        hilog.info(DOMAINID, TAG, `Succeeded in fetching manifestUrl, manifestUrl = ${manifestUrl}`);
      } catch (error) {
        hilog.error(DOMAINID, TAG, `Failed to fetch manifestUrl, errCode: ${error.code}, errMessage: ${error.message}`);
        return;
      }
      // Obtain the download task list from a Huawei CDN when manifestUrl is not empty or from a third-party CDN when manifestUrl is empty.
    }
    ```
  2. The game calls the [on('progress')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/graphics-accelerate-assetdownloadmanager#assetdownloadmanageronprogress) method to listen to the asset download progress. The game calls the [on('pause')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/graphics-accelerate-assetdownloadmanager#assetdownloadmanageronpause) method to listen to whether the download task is paused. The game calls the [on('complete')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/graphics-accelerate-assetdownloadmanager#assetdownloadmanageroncomplete) method to listen to whether the asset is successfully downloaded. The game calls the [on('fail')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/graphics-accelerate-assetdownloadmanager#assetdownloadmanageronfail) method to listen to whether the download task fails.
    ```
    // assetDownloadManager.on('progress').
    onProgressCallback: (progressArray: assetDownloadManager.DownloadProgressInfo[]) => void = (progressArray) => {
      hilog.info(DOMAINID, TAG, `onProgressCallback progressArray length: ${progressArray.length}`);
      // Add the logic for handling download progress.
      // ...
    }
    // assetDownloadManager.on('pause').
    onPauseCallback: (downloadTaskInfo: assetDownloadManager.AssetDownloadTask) => void = (downloadTaskInfo) => {
      hilog.info(DOMAINID, TAG, `task identifier = ${downloadTaskInfo.config.identifier} has paused.`);
      // Add the logic for handling download pausing.
    }
    // assetDownloadManager.on('complete').
    onCompleteCallback: (completeInfo: assetDownloadManager.DownloadCompletedInfo) => void = async (completeInfo) => {
      hilog.info(DOMAINID, TAG, `task identifier = ${completeInfo.downloadTask.config.identifier} has completed.`);
      // Add the logic for handling download success.
      // ...
    }
    // assetDownloadManager.on('fail').
    onFailedCallback: (failedInfo: assetDownloadManager.DownloadFailedInfo) => void = async (failedInfo) => {
      hilog.info(DOMAINID, TAG, `task identifier = ${failedInfo.downloadTask.config.identifier} has failed.`);
      // Add the logic for handling download failure.
      // ...
    }
    // ...
      // Subscribe to download status and progress events.
      try {
        assetDownloadManager.on('progress', this.onProgressCallback);
        assetDownloadManager.on('pause', this.onPauseCallback);
        assetDownloadManager.on('complete', this.onCompleteCallback);
        assetDownloadManager.on('fail', this.onFailedCallback);
      } catch (error) {
        hilog.error(DOMAINID,
          TAG, `assetDownloadManager.on failed, errCode: ${error.code}, errMessage: ${error.message}`);
        return;
      }
      // ...
    ```
  3. The game calls the [addAssetDownloadTask](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/graphics-accelerate-assetdownloadmanager#assetdownloadmanageraddassetdownloadtask) method to add an asset download task.
    ```
    async addAssetDownloadTask() {
      // Construct the download task configuration information.
      let assetDownload: assetDownloadManager.AssetDownloadConfig = {
        fileName: 'fileName', // File name of an asset to be downloaded.
        url: 'url', // URL of an asset to be downloaded.
        isEssential: false, // Indicates whether the asset to be downloaded is essential.
        identifier: 'identifier', // Identifier information.
        groupId: 'groupId' // Group ID, which is used to identify the asset version information.
      }
      try {
        // Add an asset download task.
        // Pass a proper context based on the code context.
        const taskId: string = await assetDownloadManager.addAssetDownloadTask(this.context_, assetDownload);
        hilog.info(DOMAINID, TAG, `Succeeded in adding assetDownloadTask`);
      } catch (error) {
        hilog.error(DOMAINID, TAG, `Failed to add assetDownloadTask, errCode:${error.code}, errMessage:${error.message}`);
      }
    }
    ```
  4. The game calls the [off('progress')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/graphics-accelerate-assetdownloadmanager#assetdownloadmanageroffprogress) method to cancel listening to the asset download progress. The game calls the [off('pause')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/graphics-accelerate-assetdownloadmanager#assetdownloadmanageroffpause) method to cancel listening to the download task pause event. The game calls the [off('complete')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/graphics-accelerate-assetdownloadmanager#assetdownloadmanageroffcomplete) method to cancel listening to the asset download success event. The game calls the [off('fail')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/graphics-accelerate-assetdownloadmanager#assetdownloadmanagerofffail) method to cancel listening to the asset download failure event.
    ```
    // Unsubscribe from download status and progress events.
    try {
      assetDownloadManager.off('progress', this.onProgressCallback);
      assetDownloadManager.off('pause', this.onPauseCallback);
      assetDownloadManager.off('complete', this.onCompleteCallback);
      assetDownloadManager.off('fail', this.onFailedCallback);
    } catch (error) {
      hilog.error(DOMAINID,
        TAG, `assetDownloadManager.off failed, errCode: ${error.code}, errMessage: ${error.message}`);
    }
    ```

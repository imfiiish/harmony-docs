---
title: "Asset Download Switching from the System Background to the App Foreground"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/graphics-accelerate-assetdownload-back-fore
fileName: graphics-accelerate-assetdownload-back-fore
lang: en
section: "Guides and API references > Guides > Graphics > Graphics Accelerate Kit > Game Asset Acceleration Service > Background Download of Assets"
updated: "2026-12-02 11:47:20"
---
# Asset Download Switching from the System Background to the App Foreground

If the game is launched during silent download in the system background, the app foreground will take over the download task and continue the asset download.

#### Service Process

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7/v3/hRxUlCx4TIq_Joqe991b1Q/en-us_image_0000002828550123.png?HW-CC-KV=V1&HW-CC-Date=20261205T130453Z&HW-CC-Expire=31536000000&HW-CC-Sign=4EAEAC93F772BCD9AF942C87F9C1403094E6B4A49E02221EB549E6A3E729A4F7)

1. After a user installs or updates a game on AppGallery or when the system detects that the user device becomes idle, the game asset acceleration service enables the asset background download function.
2. The game asset acceleration service passes the asset list **manifestUrl** to the asset acceleration ExtensionAbility, requesting to obtain a download task list.
3. The game implements the [onDownloadContentRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/graphics-accelerate-extensionability#ondownloadcontentrequest) method of the ExtensionAbility to parse the asset list file specified by **manifestUrl**, compares local assets, and generates an asset download task list. If **manifestUrl** is not empty, the asset acceleration ExtensionAbility obtains the download task list from a Huawei CDN. If **manifestUrl** is empty, it obtains the download task list from a third-party CDN.
4. The asset acceleration ExtensionAbility returns [AssetDownloadConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/graphics-accelerate-assetdownloadmanager#assetdownloadconfig), which is the configuration information list about a maximum of 200 download tasks, to the game asset acceleration service.
5. The game asset acceleration service downloads assets one by one from the Huawei CDN or third-party CDN based on the configuration information list.
6. Each time a download task is complete, the game asset acceleration service notifies the asset acceleration ExtensionAbility of the download status of this task.
7. The game implements the [onBackgroundDownloadSucceeded](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/graphics-accelerate-extensionability#onbackgrounddownloadsucceeded) method of the asset acceleration ExtensionAbility to receive information about successful download tasks and perform operations (such as transferring or decompressing the files) on asset files in the download path. The game implements the [onBackgroundDownloadFailed](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/graphics-accelerate-extensionability#onbackgrounddownloadfailed) method of the asset acceleration ExtensionAbility to receive the information about download tasks in the failed state, and automatically processes the failed tasks based on the failure cause in [DownloadFault](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/graphics-accelerate-assetdownloadmanager#downloadfault).
8. The user launches the game app when assets are being downloaded in the background.
9. The game asset acceleration service notifies the asset acceleration ExtensionAbility that the asset background download function is to be disabled.
10. The game asset acceleration service disables the asset background download function.
11. The game subscribes to download progress and status events from the game asset acceleration service. The game calls the [on('progress')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/graphics-accelerate-assetdownloadmanager#assetdownloadmanageronprogress) method to listen to the asset download progress. The game calls the [on('pause')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/graphics-accelerate-assetdownloadmanager#assetdownloadmanageronpause) method to listen to whether the download task is paused. The game calls the [on('complete')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/graphics-accelerate-assetdownloadmanager#assetdownloadmanageroncomplete) method to listen to whether the asset is successfully downloaded. The game calls the [on('fail')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/graphics-accelerate-assetdownloadmanager#assetdownloadmanageronfail) method to listen to whether the download task fails.
12. The game asset acceleration service continues to download assets.
13. Each time a download task is complete, the game asset acceleration service notifies the game of the download progress and status of this task.
14. When receiving [DownloadCompletedInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/graphics-accelerate-assetdownloadmanager#downloadcompletedinfo) from the [on('complete')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/graphics-accelerate-assetdownloadmanager#assetdownloadmanageroncomplete) method, which indicates that the download is successful, the game can perform operations on the asset files (such as transferring or decompressing the files) in the download path. When receiving [DownloadFailedInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/graphics-accelerate-assetdownloadmanager#downloadfailedinfo) from the [on('fail')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/graphics-accelerate-assetdownloadmanager#assetdownloadmanageronfail) method, which indicates that the download task fails, the game can implement the processing logic based on [DownloadFault](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/graphics-accelerate-assetdownloadmanager#downloadfault). When receiving [AssetDownloadTask](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/graphics-accelerate-assetdownloadmanager#assetdownloadtask) from the [on('pause')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/graphics-accelerate-assetdownloadmanager#assetdownloadmanageronpause) method, which indicates that the download task is paused, the game can call the [resumeAssetDownloadTask](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/graphics-accelerate-assetdownloadmanager#assetdownloadmanagerresumeassetdownloadtask) method with the task ID to resume the paused download task.
15. The game unsubscribes from download progress and status events from the game asset acceleration service. The game calls the [off('progress')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/graphics-accelerate-assetdownloadmanager#assetdownloadmanageroffprogress) method to cancel listening to the asset download progress. The game calls the [off('pause')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/graphics-accelerate-assetdownloadmanager#assetdownloadmanageroffpause) method to cancel listening to the download task pause event. The game calls the [off('complete')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/graphics-accelerate-assetdownloadmanager#assetdownloadmanageroffcomplete) method to cancel listening to the asset download success event. The game calls the [off('fail')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/graphics-accelerate-assetdownloadmanager#assetdownloadmanagerofffail) method to cancel listening to the asset download failure event.

#### Development Procedure

1. Add configuration information.
  Add information about the asset acceleration ExtensionAbility under **extensionAbilities** in the **src/main/module.json5** file.
  ```
  "extensionAbilities": [
    {
      "name": "AssetAccelExtAbility", // Name of the asset acceleration ExtensionAbility component.
      "srcEntry": "./ets/extensionability/AssetAccelExtAbility.ets", // Code path of the asset acceleration ExtensionAbility component.
      "type": "assetAcceleration"
    }
  ],
  ```
2. Import the module information.
  Create the **extensionability** folder and **AssetAccelExtAbility.ets** file, import **assetDownloadManager**, **AssetAccelerationExtensionAbility**, and other related modules, and add the **AssetAccelExtAbility** class which inherits from **AssetAccelerationExtensionAbility**.
  For details about the constraints on calling the **AssetAccelerationExtensionAbility** API, see [Constraints](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/graphics-accelerate-extensionability#constraints) in the API.
  ```
  import { BusinessError } from '@kit.BasicServicesKit';
  import { common } from '@kit.AbilityKit';
  import {
    assetDownloadManager,
    AssetAccelerationExtensionAbility,
    AssetAccelerationExtensionInfo,
    ContentRequestType
  } from '@kit.GraphicsAccelerateKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  ```
3. Implement the function of resuming asset download when switching from the system background to the app foreground.
  1. The game implements the [onDownloadContentRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/graphics-accelerate-extensionability#ondownloadcontentrequest) method to collect the asset download task list.
    ```
    async onDownloadContentRequest(requestType: ContentRequestType, manifestURL: string,
      assetAccelerationExtensionInfo: AssetAccelerationExtensionInfo):
      Promise<assetDownloadManager.AssetDownloadConfig[]> {
      hilog.info(DOMAINID,
        TAG, `onDownloadContentRequest enter, requestType: ${requestType}, manifestURL: ${manifestURL}.`);
      // 1. Obtain the download task list based on manifestUrl. 2. If manifestUrl is not empty, obtain the list from a Huawei CDN. If manifestUrl is empty, obtain the list from a third-party CDN. 3. Return the download task list.
      // ...
      let downloadConfigArr: Array<assetDownloadManager.AssetDownloadConfig> = [];
      return downloadConfigArr;
    }
    ```
  2. The game implements the [onBackgroundDownloadSucceeded](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/graphics-accelerate-extensionability#onbackgrounddownloadsucceeded) method to receive successful download tasks and perform operations (such as transferring or decompressing) on asset files in the download path.
    ```
    async onBackgroundDownloadSucceeded(downloadTask: assetDownloadManager.AssetDownloadTask,
      filePath: string): Promise<void> {
      hilog.info(DOMAINID,
        TAG, `onBackgroundDownloadSucceeded enter, taskId is ${downloadTask.taskId}, filePath = ${filePath}`);
      // Add the logic for performing operations such as transferring downloaded assets.
      // ...
    }
    ```
  3. The game implements the [onBackgroundDownloadFailed](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/graphics-accelerate-extensionability#onbackgrounddownloadfailed) method to receive download tasks in the failed state and automatically processes the failed tasks based on the failure cause in [DownloadFault](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/graphics-accelerate-assetdownloadmanager#downloadfault).
    ```
    async onBackgroundDownloadFailed(downloadTask: assetDownloadManager.AssetDownloadTask,
      fault: assetDownloadManager.DownloadFault): Promise<void> {
      hilog.info(DOMAINID,
        TAG, `onBackgroundDownloadFailed enter, download url: ${downloadTask.config.url}, err: ${fault}`);
      // Add the logic for handling download failure.
      // ...
    }
    ```
  4. The game implements the [onExtensionWillTerminate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/graphics-accelerate-extensionability#onextensionwillterminate) method to receive the notification that the background asset download function is disabled by the game asset acceleration service.
    ```
    async onExtensionWillTerminate(error?: BusinessError): Promise<void> {
      // Avoid time-consuming operations.
      if (!error) {
        hilog.info(DOMAINID, TAG, `onExtensionWillTerminate enter, BusinessError is null`);
        // Add handling logic such as asset cleanup.
        return;
      }
      hilog.error(DOMAINID, TAG, `onExtensionWillTerminate enter, BusinessError: ${error?.code}, msg: ${error?.message}`);
      // Add the logic for handling an abnormal termination.
    }
    ```
  5. The game calls the [on('progress')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/graphics-accelerate-assetdownloadmanager#assetdownloadmanageronprogress) method to listen to the asset download progress. The game calls the [on('pause')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/graphics-accelerate-assetdownloadmanager#assetdownloadmanageronpause) method to listen to whether the download task is paused. The game calls the [on('complete')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/graphics-accelerate-assetdownloadmanager#assetdownloadmanageroncomplete) method to listen to whether the asset is successfully downloaded. The game calls the [on('fail')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/graphics-accelerate-assetdownloadmanager#assetdownloadmanageronfail) method to listen to whether the download task fails.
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
  6. The game calls the [off('progress')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/graphics-accelerate-assetdownloadmanager#assetdownloadmanageroffprogress) method to cancel listening to the asset download progress. The game calls the [off('pause')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/graphics-accelerate-assetdownloadmanager#assetdownloadmanageroffpause) method to cancel listening to the download task pause event. The game calls the [off('complete')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/graphics-accelerate-assetdownloadmanager#assetdownloadmanageroffcomplete) method to cancel listening to the asset download success event. The game calls the [off('fail')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/graphics-accelerate-assetdownloadmanager#assetdownloadmanagerofffail) method to cancel listening to the asset download failure event.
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

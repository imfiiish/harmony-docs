---
title: "Extension-Initiated System-Managed Download"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/graphics-accelerate-assetdownload-back-system
fileName: graphics-accelerate-assetdownload-back-system
lang: en
section: "Guides and API references > Guides > Graphics > Graphics Accelerate Kit > Game Asset Acceleration Service > Background Download of Assets > Asset Download in the System Background"
updated: "2026-12-02 11:47:23"
---
# Extension-Initiated System-Managed Download

After a user installs or updates a game on AppGallery or when the user device becomes idle, if the game is not started and the system detects asset updates, the **system's downloader** (that is, the game asset acceleration service) is used to automatically download assets.

#### Service Process

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/90/v3/pa8cBJndQyCPq-vONu_DAA/en-us_image_0000002828670047.png?HW-CC-KV=V1&HW-CC-Date=20261205T130453Z&HW-CC-Expire=31536000000&HW-CC-Sign=4C7C980A274E794E197B7EB019247C3B89B93C1D2269CCC0A07A21865BBE1015)

1. After a user installs or updates a game on AppGallery or when the system detects that the user device becomes idle, the game asset acceleration service enables the asset background download function.
2. The game asset acceleration service obtains related asset download configuration information from AppGallery Connect, such as the download type, CDN type, **manifestUrl**, and domain name trustlist. For details about the asset download configuration information, please refer to [Releasing an Asset Download Task](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/graphics-accelerate-assetdownload-release).
3. The game asset acceleration service wakes up the ExtensionAbility process and calls the [onDownloadContentRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/graphics-accelerate-extensionability#ondownloadcontentrequest) API to pass the asset list **manifestUrl** and other information, to obtain the configuration information list about download tasks.
4. The game implements the [onDownloadContentRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/graphics-accelerate-extensionability#ondownloadcontentrequest) method of the asset acceleration ExtensionAbility to generate an asset download task list. If **manifestUrl** is not empty, the game parses the asset list file pointed by **manifestUrl** and generates a download task list of assets hosted on a Huawei CDN. If **manifestUrl** is empty, the game generates a download task list of assets hosted on a third-party CDN.
5. The asset acceleration ExtensionAbility returns [AssetDownloadConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/graphics-accelerate-assetdownloadmanager#assetdownloadconfig), which is the configuration information list about a maximum of 200 download tasks, to the game asset acceleration service.
6. The game asset acceleration service downloads assets one by one from the Huawei CDN or third-party CDN based on the configuration information list.
7. Each time a download task is complete, the game asset acceleration service notifies the asset acceleration ExtensionAbility of the download status of this task.
8. The game implements the [onBackgroundDownloadSucceeded](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/graphics-accelerate-extensionability#onbackgrounddownloadsucceeded) method of the asset acceleration ExtensionAbility to receive information about successful download tasks and perform operations (such as transferring or decompressing the files) on asset files in the download path. The game implements the [onBackgroundDownloadFailed](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/graphics-accelerate-extensionability#onbackgrounddownloadfailed) method of the asset acceleration ExtensionAbility to receive the information about download tasks in the failed state, and automatically processes the failed tasks based on the failure cause in [DownloadFault](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/graphics-accelerate-assetdownloadmanager#downloadfault).
9. After completing all download tasks, the game asset acceleration service calls the [onExtensionWillTerminate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/graphics-accelerate-extensionability#onextensionwillterminate) method to notify the asset acceleration ExtensionAbility.
10. The game asset acceleration service disables the asset background download function.

#### API Description

For details about the APIs, see [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/graphics-accelerate-extensionability).

| API | Description |
| --- | --- |
| [onDownloadContentRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/graphics-accelerate-extensionability#ondownloadcontentrequest)(requestType: ContentRequestType, manifestUrl: string, assetAccelerationExtensionInfo: AssetAccelerationExtensionInfo): Promise<assetDownloadManager.AssetDownloadConfig[]> | Obtains the asset download task list when the app is installed or updated, or when the user device is idle. The number of tasks returned cannot exceed 200. This API returns the result asynchronously through a promise. |
| [onBackgroundDownloadSucceeded](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/graphics-accelerate-extensionability#onbackgrounddownloadsucceeded)(downloadTask: assetDownloadManager.AssetDownloadTask, filePath: string): Promise<void> | Notifies the asset acceleration ExtensionAbility of download success. The API is executed when a system background download task is successful. This API returns the result asynchronously through a promise. |
| [onBackgroundDownloadFailed](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/graphics-accelerate-extensionability#onbackgrounddownloadfailed)(downloadTask: assetDownloadManager.AssetDownloadTask, fault: assetDownloadManager.DownloadFault): Promise<void> | Notifies the asset acceleration ExtensionAbility of download failure. The API is executed when a system background download task fails. This API returns the result asynchronously through a promise. |
| [onExtensionWillTerminate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/graphics-accelerate-extensionability#onextensionwillterminate)(error?: BusinessError<void>): Promise<void> | Notifies the asset acceleration ExtensionAbility that the asset background download function is to be disabled. The API is executed when the asset acceleration ExtensionAbility will terminate, either normally or due to a scheduling error. You are advised to perform operations such as asset cleanup in this API. Avoid time-consuming operations. This API returns the result asynchronously through a promise. |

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
3. Implement the extension-initiated system-managed download.
  1. The game implements the [onDownloadContentRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/graphics-accelerate-extensionability#ondownloadcontentrequest) method to collect the asset download task list.
    If the API needs to use a context of the common.Context type, you can obtain the context object of the common.ExtensionContext type from **this.context**.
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

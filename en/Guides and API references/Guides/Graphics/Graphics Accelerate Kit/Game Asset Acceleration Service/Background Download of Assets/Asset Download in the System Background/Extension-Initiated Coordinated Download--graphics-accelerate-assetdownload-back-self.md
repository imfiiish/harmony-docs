---
title: "Extension-Initiated Coordinated Download"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/graphics-accelerate-assetdownload-back-self
fileName: graphics-accelerate-assetdownload-back-self
lang: en
section: "Guides and API references > Guides > Graphics > Graphics Accelerate Kit > Game Asset Acceleration Service > Background Download of Assets > Asset Download in the System Background"
updated: "2026-12-02 11:47:24"
---
# Extension-Initiated Coordinated Download

The function of extension-initiated coordinated download is supported since version 5.1.1(19).

After a user installs or updates a game on AppGallery or when the user device becomes idle, if the game is not started and the system detects asset updates, the **app's downloader** is used to automatically download assets.

#### Service Process

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d2/v3/uxpWXqHeRrC5bwM0Dm2Lbg/en-us_image_0000002800270160.png?HW-CC-KV=V1&HW-CC-Date=20261205T130453Z&HW-CC-Expire=31536000000&HW-CC-Sign=28448DABE178E96B256F3FEF642ACE5AFB1B932D24C804E5564A4D4C7E5C46C7)

1. After a user installs or updates a game on AppGallery or when the system detects that the user device becomes idle, the game asset acceleration service enables the asset background download function.
2. The game asset acceleration service obtains related asset download configuration information from AppGallery Connect, such as the download type, CDN type, **manifestUrl**, and domain name trustlist. For details about the asset download configuration information, please refer to [Releasing an Asset Download Task](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/graphics-accelerate-assetdownload-release).
3. The game asset acceleration service wakes up the ExtensionAbility process and calls the [onDownloadWithAppControl](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/graphics-accelerate-extensionability#ondownloadwithappcontrol) method to pass information such as the **manifestUrl** asset list.
4. The game implements the [onDownloadWithAppControl](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/graphics-accelerate-extensionability#ondownloadwithappcontrol) method of the asset acceleration ExtensionAbility and calls its own downloader to download the game asset. If **manifestUrl** is not empty, the game parses the asset list file pointed by **manifestUrl** and generates a download task list of assets hosted on a Huawei CDN. If **manifestUrl** is empty, the game generates a download task list of assets hosted on a third-party CDN.
5. The app's downloader checks whether there are download tasks to be executed. If so, it downloads assets asynchronously and returns the result **true** to the game asset acceleration service. If not, it returns the result **false** to the game asset acceleration service and this service will then disable the asset background download function.
6. When downloading assets, the app's downloader synchronizes the download progress information to the asset acceleration ExtensionAbility.
7. The asset acceleration ExtensionAbility calls the [reportDownloadProgress](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/graphics-accelerate-assetdownloadmanager#assetdownloadmanagerreportdownloadprogress) method to report the download progress to the game asset acceleration service.
8. After completing the download, the app's downloader synchronizes the download completion information to the asset acceleration ExtensionAbility.
9. The asset acceleration ExtensionAbility calls the [reportDownloadProgress](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/graphics-accelerate-assetdownloadmanager#assetdownloadmanagerreportdownloadprogress) method to report download completion to the game asset acceleration service.
10. After receiving the download completion information, the game asset acceleration service calls the [onExtensionWillTerminate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/graphics-accelerate-extensionability#onextensionwillterminate) method to notify the asset acceleration ExtensionAbility that the current process will be terminated.
11. The game asset acceleration service disables the asset background download function.

#### API Description

For details about the APIs, see [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/graphics-accelerate-extensionability).

| API | Description |
| --- | --- |
| [onDownloadWithAppControl](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/graphics-accelerate-extensionability#ondownloadwithappcontrol)(requestType: ContentRequestType, manifestUrl: string, assetAccelerationExtensionInfo: AssetAccelerationExtensionInfo): Promise<boolean> | Triggers the ExtensionAbility to initiate coordinated download when the app is installed or updated, or when the user device is idle. If there is an asset download task, **true** is returned. Otherwise, **false** is returned. This API returns the result asynchronously through a promise. |
| [reportDownloadProgress](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/graphics-accelerate-assetdownloadmanager#assetdownloadmanagerreportdownloadprogress)(progressInfo: AppDownloadProgress): void | Reports the download progress information synchronized from the app's downloader. |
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
  Create the **extensionability** folder and **AssetAccelExtAbility.ets** file under **ets**, import **assetDownloadManager**, **AssetAccelerationExtensionAbility**, and other related modules, and add the **AssetAccelExtAbility** class which inherits from **AssetAccelerationExtensionAbility**.
  For details about the constraints on calling the **AssetAccelerationExtensionAbility** API, see [Constraints](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/graphics-accelerate-extensionability#constraints) in the API.
  ```
  import { BusinessError } from '@kit.BasicServicesKit';
  import { deviceInfo } from '@kit.BasicServicesKit';
  import { common } from '@kit.AbilityKit';
  import { assetDownloadManager, AssetAccelerationExtensionAbility, AssetAccelerationExtensionInfo, ContentRequestType } from '@kit.GraphicsAccelerateKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  ```
3. Implement the extension-initiated coordinated download function.
  1. The game implements the [onDownloadWithAppControl](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/graphics-accelerate-extensionability#ondownloadwithappcontrol) method and calls its own downloader to download the asset.
    If the API needs to use a context of the common.Context type, you can obtain the context object of the common.ExtensionContext type from **this.context**.
    ```
    async onDownloadWithAppControl(requestType: ContentRequestType, manifestUrl: string,
      aaAppExtensionInfo: AssetAccelerationExtensionInfo): Promise<boolean> {
      hilog.info(DOMAINID, TAG, `onDownloadWithAppControl enter; requestType = ${requestType}`);
      // If there is a download task, true is returned and the app's downloader is called to download assets. Otherwise, false is returned.
      // ...
      let hasDownloadTask = true;
      await Promise.resolve();
      return hasDownloadTask;
    }
    ```
  2. During the download and after the download is complete, the app's downloader synchronizes the download information to the asset acceleration ExtensionAbility. The asset acceleration ExtensionAbility calls the [reportDownloadProgress](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/graphics-accelerate-assetdownloadmanager#assetdownloadmanagerreportdownloadprogress) method to report the download progress and completion information to the game asset acceleration service.
    ```
    try {
      let progressInfo: assetDownloadManager.AppDownloadProgress = {
        totalBytesWritten: this.progress.totalBytesWritten,
        totalExpectedBytes: this.progress.totalExpectedBytes,
        totalFiles: this.progress.totalFiles,
        successCount: this.progress.successCount,
        failureCount: this.progress.failureCount,
        status: this.progress.status == 'inProgress' ? assetDownloadManager.AppDownloadStatus.IN_PROGRESS :
          assetDownloadManager.AppDownloadStatus.FINISH
      }
      // Check whether the current HarmonyOS SDK version is 6.1.0(23) or later.
      if (deviceInfo.sdkApiVersion >= 23) {
        progressInfo.resourceType = assetDownloadManager.ResourceType.RELEASED
      }
      assetDownloadManager.reportDownloadProgress(progressInfo);
      hilog.info(DOMAINID, TAG, `Succeeded in reporting downloadProgress`);
    } catch (error) {
      hilog.error(DOMAINID, TAG, `Failed to report downloadProgress, errCode:${error.code}, errMessage:${error.message}`);
    }
    ```
  3. The game implements the [onExtensionWillTerminate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/graphics-accelerate-extensionability#onextensionwillterminate) method to receive the notification that the background asset download function is disabled by the game asset acceleration service.
    ```
    async onExtensionWillTerminate(error?: BusinessError): Promise<void> {
      // Avoid time-consuming operations.
      if (error) {
        hilog.error(DOMAINID, TAG, `onExtensionWillTerminate enter, TerminateReason:${error?.code}, msg:${error?.message}.`);
        // Add the logic for handling an abnormal termination.
        return;
      }
      // Add handling logic such as asset cleanup.
      // ...
    }
    ```

---
title: "Update on AppGallery"
source: https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/atomic-appgallery-update
fileName: atomic-appgallery-update
lang: en
section: "Development and testing > Atomic service development > Guides > Developing an Atomic Service with ArkTS > Atomic Service Development > Operations Fulfillment Capability Development > AppGallery"
updated: "2026-11-19 02:50:19"
---
# Update on AppGallery

As an atomic service developer, you can enable or disable update detection for your atomic service. You will receive notifications indicating whether a new version is available. If an update is detected, the new version can be automatically downloaded, and you will be notified upon successful download.

#### Use Cases

When your atomic service encounters critical bugs or security vulnerabilities, and an updated version has already been released on AppGallery, this feature enables update detection, allowing you to prompt users to install the latest version.

#### Service Process

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4c/v3/9CJ0dc0vQCSvGvSwaMfjhg/en-us_image_0000002787027478.png?HW-CC-KV=V1&HW-CC-Date=20261205T130654Z&HW-CC-Expire=31536000000&HW-CC-Sign=5C5A913D9994F40D53FB93C1BD4ACA49053C97E8F3DAE018AA758851C3644BFB)

1. The atomic service calls the **on** API for detecting atomic service updates.
2. The **on** API notifies the atomic service of whether a new version is available via a callback.
3. The atomic service calls the **off** API to cancel the update detection after receiving the callback indicating that no new version is available or the download is complete.

#### API Description

The update service provides the following APIs. For details, please refer to the [API reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-updatemanager).

| API | Description |
| --- | --- |
| [on](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-updatemanager#updatemanageronupdatechange)(type: 'updateChange', callback: Callback<[UpdateSessionState](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-updatemanager#updatesessionstate)>, timeout?: number): void | Detects atomic service updates. |
| [off](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-updatemanager#updatemanageroffupdatechange)(type: 'updateChange', callback?: Callback<[UpdateSessionState](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-updatemanager#updatesessionstate)>): void | Cancels the detection of atomic service updates. This API must be used together with the **on** API. |

#### Development Procedure

1. Import the **updateManager** module and related common modules.
  ```
  import { updateManager } from '@kit.AppGalleryKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  import { abilityManager } from '@kit.AbilityKit';
  ```
2. Construct an input parameter.
  The input parameter is a callback of the Callback<[UpdateSessionState](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-updatemanager#updatesessionstate)> type.
  ```
  let callback = (state: updateManager.UpdateSessionState) => {
        if (state.code === updateManager.RequestErrorCode.NO_UPGRADE) {
          hilog.info (0, 'TAG', `on success, no need update`);
          updateManager.off('updateChange');
        } else if (state.code === updateManager.RequestErrorCode.NEED_UPGRADE) {
          hilog.info (0, 'TAG', `on success, need update`);
        } else if (state.code === updateManager.RequestErrorCode.DOWNLOADED) {
          hilog.info (0, 'TAG', `on success, need update and download success`);
          // Call the off API to cancel update detection after receiving the callback indicating that the download is complete.
          updateManager.off('updateChange');
          // Display a pop-up to notify users of the new version and prompt them to restart the atomic service.
          abilityManager.restartSelfAtomicService(getContext());
       }
  };
  ```
3. Call the [on](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-updatemanager#updatemanageronupdatechange) API to detect atomic service updates.
  ```
  try {
    updateManager.on('updateChange', callback, 20);
  } catch (error) {
    hilog.error(0, 'TAG', `on Error.code is ${error.code}, message is ${error.message}`);
  }
  ```

---
title: "Update on AppGallery"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/store-update
fileName: store-update
lang: en
section: "Guides and API references > Guides > Application Services > AppGallery Kit"
updated: "2026-12-02 11:48:20"
---
# Update on AppGallery

This feature provides version detection and in-app update reminders for apps that have been released, so that you can notify users of the latest version.

#### Use Cases

After your app is launched or when a user proactively checks for a new version, you can use this service to determine if an update is available. If there is a new version, this service can display update reminders to users.

#### Service Process

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/db/v3/IKoidQJxTs2XHD5qOwRuKg/en-us_image_0000002800110294.png?HW-CC-KV=V1&HW-CC-Date=20261205T130455Z&HW-CC-Expire=31536000000&HW-CC-Sign=3C11FDD08D72921230793E0DD7FC85DFB7D1079D4C8DA47F835718135A521711)

1. The app calls the API for checking for updates.
2. The API returns the result about whether a new version is available.
3. Call the API for displaying an update pop-up.
4. The display result is returned to the app.

#### Constraints

- The Update on AppGallery feature supports phones, tablets, and PCs/2-in-1 devices. Support for TVs is available starting from 5.1.1(19), and for wearables starting from 6.0.0(20).
- The Update on AppGallery feature does not support the Emulator. Use a real device for debugging. If you use this service in the Emulator, the message "Unable to load content. Tap the screen to retry." will be displayed.
- The app must have been released on AppGallery.

#### API Description

The Update on AppGallery feature provides the following APIs. For details, please refer to the [API reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-updatemanager).

| API | Description |
| --- | --- |
| [checkAppUpdate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-updatemanager#updatemanagercheckappupdate)(context: [common.UIAbilityContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext)): Promise<[CheckUpdateResult](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-updatemanager#checkupdateresult)> | Detects whether a new version is available. |
| [showUpdateDialog](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-updatemanager#updatemanagershowupdatedialog)(context:[common.UIAbilityContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext)): Promise<[ShowUpdateResultCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-updatemanager#showupdateresultcode)> | Displays an update pop-up. |

#### Development Procedure

#### Detecting Whether a New App Version Is Available

1. Import the **updateManager** module and related common modules.
  ```
  import { updateManager } from '@kit.AppGalleryKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  import type { common } from '@kit.AbilityKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  ```
2. Construct an input parameter, which is a context of the [common.UIAbilityContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext) type.
  ```
  let context: common.UIAbilityContext = this.getUIContext().getHostContext() as common.UIAbilityContext;
  ```
3. Call the [checkAppUpdate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-updatemanager#updatemanagercheckappupdate) API to check whether a new app version is available.
  ```
  try {
    updateManager.checkAppUpdate(context)
      .then((checkResult: updateManager.CheckUpdateResult) => {
        hilog.info(0, 'TAG', 'Succeeded in checking Result updateAvailable:' + checkResult.updateAvailable);
      }).catch((error: BusinessError) => {
      hilog.error(0, 'TAG', `checkAppUpdate onError.code is ${error.code}, message is ${error.message}`);
    });
  } catch (error) {
    hilog.error(0, 'TAG', `checkAppUpdate onError.code is ${error.code}, message is ${error.message}`);
  }
  ```

- An update can be detected only if the locally installed version is lower than the version released on AppGallery.
- The signature of the locally installed version must be the same as that of the version released on AppGallery.
- Currently, closed testing and open testing are not supported.

#### Displaying an Update Pop-up

1. Import the **updateManager** module and related common modules.
  ```
  import { updateManager } from '@kit.AppGalleryKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  import type { common } from '@kit.AbilityKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  ```
2. Construct an input parameter, which is a context of the [common.UIAbilityContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext) type.
  ```
  let context: common.UIAbilityContext = this.getUIContext().getHostContext() as common.UIAbilityContext;
  ```
3. Call the [showUpdateDialog](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-updatemanager#updatemanagershowupdatedialog) API to display the update pop-up.
  ```
  try {
    updateManager.showUpdateDialog(context)
      .then((resultCode: updateManager.ShowUpdateResultCode) => {
        hilog.info(0, 'TAG', 'Succeeded in showing UpdateDialog resultCode:' + resultCode);
      })
      .catch((error: BusinessError) => {
        hilog.error(0, 'TAG', `showUpdateDialog onError.code is ${error.code}, message is ${error.message}`);
      });
  } catch (error) {
    hilog.error(0, 'TAG', `showUpdateDialog onError.code is ${error.code}, message is ${error.message}`);
  }
  ```

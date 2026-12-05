---
title: "(Recommended) Disabling the App's Youth Mode"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-appself-turn-off-minorsprotection
fileName: account-appself-turn-off-minorsprotection
lang: en
section: "Guides and API references > Guides > Application Services > Account Kit > Youth Mode > Synchronization of the Device's Youth Mode Status to an App > Disabling the Youth Mode Within an App"
updated: "2026-12-02 11:49:37"
---
# (Recommended) Disabling the App's Youth Mode

#### Use Cases

While the device's youth mode is enabled, users want to separately disable the app's youth mode, with the device's youth mode remaining turned on.

When a user wants to disable the youth mode of an app, the app can call the [verifyMinorsProtectionCredential](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-minorsprotection#verifyminorsprotectioncredential) API to verify the user's identity. After the verification is successful, the youth mode of the app can be disabled.

Compared with disabling the device's youth mode, separately disabling the app's youth mode is recommended and easier to operate. The operation of separately disabling the app's youth mode needs to be recorded on the app side, such as through **userTurnOffFlag**, to facilitate subsequent possible synchronizations with the device's youth mode status. When the app is restarted:

1. If the app detects that the value of **userTurnOffFlag** is **True**, the app should keep its youth mode disabled.
2. If the app detects that the value of **userTurnOffFlag** is **False**, the app should follow the device's youth mode status.

You are advised to inform users in the UI when choosing this integration method that only the app's youth mode is disabled, while the device's youth mode remains enabled, to avoid any misunderstanding.

#### Service Process

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f2/v3/WFmdwvTRR9uqdJteKZv7Rw/en-us_image_0000002828670099.png?HW-CC-KV=V1&HW-CC-Date=20261205T130454Z&HW-CC-Expire=31536000000&HW-CC-Sign=C4C553819E0B8E2803F3E43F4F2CF035C8BA2DBC096050F6D8E30714F51582C6)

The process is as follows:

1. When the user launches your app, the app subscribes to the [youth mode enable/disable event](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-notification-events#event-description-1) to detect changes in the device's youth mode status. You can call [getMinorsProtectionInfoSync](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-minorsprotection#getminorsprotectioninfosync) or [getMinorsProtectionInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-minorsprotection#getminorsprotectioninfo) to obtain the device's youth mode information. If the device's youth mode is not enabled, set the flag indicating that the mode is disabled separately to **false**.
2. When the device's youth mode is enabled and the user needs to disable the youth mode in the app, the app can call [verifyMinorsProtectionCredential](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-minorsprotection#verifyminorsprotectioncredential) to verify the password for the device's youth mode. The app can disable its youth mode only after the password is verified successfully. At the same time, the flag indicating that the app's youth mode is disabled separately is set to **true**.

#### API Description

The following table describes the APIs for disabling the device's youth mode in an app. For details about more APIs and their usage, please refer to the [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-minorsprotection).

| API | Description |
| --- | --- |
| [getMinorsProtectionInfoSync](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-minorsprotection#getminorsprotectioninfosync)(): [MinorsProtectionInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-minorsprotection#minorsprotectioninfo) | Obtains the device's youth mode status and age group information in synchronous mode. |
| [getMinorsProtectionInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-minorsprotection#getminorsprotectioninfo)(): Promise<[MinorsProtectionInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-minorsprotection#minorsprotectioninfo)> | Obtains the device's youth mode status and age group information in asynchronous mode. |
| [verifyMinorsProtectionCredential](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-minorsprotection#verifyminorsprotectioncredential)(context: [common.Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-common#context)): Promise<boolean> | Shows the screen for verifying the parental control password in device's youth mode. |

1. The [verifyMinorsProtectionCredential](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-minorsprotection#verifyminorsprotectioncredential) API must be called within the lifecycle of a page or custom component. Otherwise, error code [401](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal#section401-parameter-check-failed) will be returned. A prerequisite for calling this API is that the device's youth mode is enabled. Calling this API when the device's youth mode is not enabled will result in error code [1009900002](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-account-kit#section1009900002-youth-mode-not-enabled).
2. When the device's youth mode is enabled and you choose to disable USB debugging, the developer debugging mode will be disabled. You can re-enable this function by doing as follows: (1) Go to **Settings** > **System & updates** > **Developer options**; (2) Tap **USB debugging**; (3) Enter the parental control password as prompted. USB debugging will be enabled once the password verification is successful.
3. If you find that the hilog in DevEco Studio is not restored to the state before the disconnection after USB debugging is enabled, run the **hdc shell hilog -G 16M** command to expand the hilog buffer. If the hilog still cannot be completely displayed, you can view the hilog locally. For more commands, see [hilog](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hilog).
4. If your app needs to frequently use the youth mode status or age group information, you are advised to cache the obtained result and subscribe to the [youth mode enable/disable event](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-notification-events#event-description-1) to update the youth mode status or age group. This avoids repeated API calls that result in longer latency.
5. When the device is powered on but not unlocked, the **minorsProtectionMode** field returned by the [getMinorsProtectionInfoSync](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-minorsprotection#getminorsprotectioninfosync) API is **false**.

#### Prerequisites

Configure signing information in automatic signing mode by referring to [Configuring Signing Information and Adding a Fingerprint](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-sign-fingerprints). Note that this API does not require configuration of the public key fingerprint or client ID, and it does not require any additional scope or permission either.

#### Development Procedure

1. Import the [minorsProtection](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-minorsprotection) module and related common modules.
  ```
  import { minorsProtection } from '@kit.AccountKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  ```
2. Subscribe to the event that the device's youth mode is enabled or disabled and obtain the device's youth mode status and age group information by referring to [Development Procedure](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-system-minorsprotection#development-procedure). When the query result is that the device's youth mode is disabled or the device's-youth-mode-disabled event is received, set the flag of separately disabling the app's youth mode to **false**.
3. When the device's youth mode is enabled and the user needs to disable the app's youth mode, call [verifyMinorsProtectionCredential](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-minorsprotection#verifyminorsprotectioncredential) to open the page for verifying the device's youth mode password. Once the verification is successful, the app's youth mode will be disabled and the flag of separately disabling the app's youth mode is set to **true**.
  ```
  // Check whether the current device supports this system capability.
  if (canIUse('SystemCapability.AuthenticationServices.HuaweiID.MinorsProtection')) {
    try {
      // Check whether the device's youth mode is supported.
      if (minorsProtection.supportMinorsMode()) {
        // The following provides only code snippets. Use it in the custom component instance and pass a valid context object.
        await minorsProtection.verifyMinorsProtectionCredential(this.getUIContext().getHostContext())
          .then((result: boolean) => {
            hilog.info(0x0000, 'testTag', `Succeeded in getting verify result is: ${result.valueOf()}`);
            // Use the result to determine whether password verification is successful and proceed accordingly. After successful verification, disable the app's youth mode and set the flag indicating that the youth mode was disabled separately to true. This flag must be cached.
            // ...
          })
          .catch((error: BusinessError<Object>) => {
            dealVerifyAllError(error);
            // ...
          });
        // ...
      } else {
        hilog.info(0x0000, 'testTag',
          'The current device environment does not support the youth mode, please check the current device environment.');
        // ...
      }
    } catch (error) {
      hilog.error(0x0000, 'testTag',
        `Failed to invoke supportMinorsMode. errCode: ${error.code}, errMessage: ${error.message}`);
      // ...
    }
  } else {
    hilog.info(0x0000, 'testTag',
      'The current device does not support the invoking of the verifyMinorsProtectionCredential interface.');
    // ...
  }
  ```
  ```
  function dealVerifyAllError(error: BusinessError<Object>): void {
    hilog.error(0x0000, 'testTag', `Failed to verify. Code: ${error.code}, message: ${error.message}`);
  }
  ```

---
title: "Disabling the Device's Youth Mode"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-system-turn-off-minorsprotection
fileName: account-system-turn-off-minorsprotection
lang: en
section: "Guides and API references > Guides > Application Services > Account Kit > Youth Mode > Synchronization of the Device's Youth Mode Status to an App > Disabling the Youth Mode Within an App"
updated: "2026-12-02 11:49:38"
---
# Disabling the Device's Youth Mode

#### Use Cases

For the device's youth mode that is enabled, users can disable it from an app.

The app calls the [leadToTurnOffMinorsMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-minorsprotection#leadtoturnoffminorsmode) API for guiding users to disable the device's youth mode. Once the parental control password is verified, the device's youth mode will be disabled.

A better choice is to disable only the app's youth mode, rather than disable the device's youth mode. (Once the device's youth mode is disabled, the youth mode of all other apps and atomic services will also be disabled.) If you provide the entry for users to disable the device's youth mode within your app, it is recommended that it show a prompt telling users that the youth mode they will disable is the device's not the app's.

#### Service Process

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/44/v3/AXPurhbNS_eZzyzAFBZ3-w/en-us_image_0000002800270208.png?HW-CC-KV=V1&HW-CC-Date=20261205T130454Z&HW-CC-Expire=31536000000&HW-CC-Sign=D92D77521EB92C73897470A446564103C0C48F1DBC30863C4D648B17FBDC0009)

The process is as follows:

1. When the user launches your app, it subscribes to the [youth mode enable/disable event](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-notification-events#event-description-1) to detect changes in the device's youth mode status. The app calls [getMinorsProtectionInfoSync](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-minorsprotection#getminorsprotectioninfosync) or [getMinorsProtectionInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-minorsprotection#getminorsprotectioninfo) to obtain the device's youth mode information.
2. When the device's youth mode is enabled and the user wants to disable the app's youth mode, the app needs to call [leadToTurnOffMinorsMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-minorsprotection#leadtoturnoffminorsmode) to guide the user step by step.

#### API Description

The table below lists the APIs for disabling the device's youth mode. For details, please refer to the [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-minorsprotection).

| API | Description |
| --- | --- |
| [getMinorsProtectionInfoSync](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-minorsprotection#getminorsprotectioninfosync)(): [MinorsProtectionInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-minorsprotection#minorsprotectioninfo) | Obtains the device's youth mode status and age group information in synchronous mode. |
| [getMinorsProtectionInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-minorsprotection#getminorsprotectioninfo)(): Promise<[MinorsProtectionInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-minorsprotection#minorsprotectioninfo)> | Obtains the device's youth mode status and age group information in asynchronous mode. |
| [leadToTurnOffMinorsMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-minorsprotection#leadtoturnoffminorsmode)(context: [common.Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-common#context)): Promise<void> | Guides users to disable the device's youth mode. |

1. The [leadToTurnOffMinorsMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-minorsprotection#leadtoturnoffminorsmode) API must be called within the lifecycle of a page or custom component.
2. When the device's youth mode is enabled and you choose to disable USB debugging, the developer debugging mode will be disabled. You can re-enable this function by doing as follows: (1) Go to **Settings** > **System & updates** > **Developer options**; (2) Tap **USB debugging**; (3) Enter the parental control password as prompted. USB debugging will be enabled once the password verification is successful.
3. After USB debugging is enabled, if you find that the hilog in DevEco Studio is not restored to the state before the unavailability of USB debugging, run the **hdc shell hilog -G 16M** command to expand the hilog buffer. If the hilog still cannot be completely displayed, you can view the hilog locally. For more commands, see [hilog](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hilog).
4. When your app calls the API for enabling or disabling the device's youth mode, if the app needs to display a toast message or pop-up to notify the user that the device's youth mode has been enabled or disabled, the toast message or pop-up must be displayed through the **then** method of the API after its call is complete; otherwise, the toast message or pop-up may fail to be displayed because the system page is not completely closed.
5. If your app needs to frequently use the device's youth mode status or age group information, you are advised to cache the obtained result and subscribe to [youth mode enable and disable events](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-notification-events#event-description-1) to update the device's youth mode status or age group. This avoids repeated API calls that result in performance loss.
6. When the device is powered on but remains locked, the **minorsProtectionMode** field returned by the [getMinorsProtectionInfoSync](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-minorsprotection#getminorsprotectioninfosync) API is **false**.

#### Prerequisites

Configure signing information in automatic signing mode by referring to [Configuring Signing Information and Adding a Fingerprint](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-sign-fingerprints). Note that this API does not require configuration of the public key fingerprint or client ID, and it does not require any additional scope or permission either.

#### Development Procedure

1. Import the [minorsProtection](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-minorsprotection) module and related common modules.
  ```
  import { minorsProtection } from '@kit.AccountKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  ```
2. Subscribe to the event that the device's youth mode is enabled or disabled and obtain the device's youth mode status and age group information by referring to [Development Procedure](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-system-minorsprotection#development-procedure).
3. When the device's youth mode is enabled and the user wants to disable the app's youth mode, the app needs to call [leadToTurnOffMinorsMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-minorsprotection#leadtoturnoffminorsmode) to guide the user step by step.
  ```
  // Check whether the current device supports this system capability.
  if (canIUse('SystemCapability.AuthenticationServices.HuaweiID.MinorsProtection')) {
    try {
      // Check whether the device's youth mode is supported.
      if (minorsProtection.supportMinorsMode()) {
        // The following provides only code snippets. Use it in a custom component instance and pass a valid context object.
        minorsProtection.leadToTurnOffMinorsMode(this.getUIContext().getHostContext())
          .then(() => {
            // The API call is complete. If a pop-up is needed, implement it here.
          })
          .catch((error: BusinessError<Object>) => {
            dealTurnOffAllError(error);
          });
      } else {
        hilog.info(0x0000, 'testTag',
          'The current device environment does not support the youth mode, please check the current device environment.');
      }
    } catch (error) {
      hilog.error(0x0000, 'testTag',
        `Failed to invoke supportMinorsMode. errCode: ${error.code}, errMessage: ${error.message}`);
    }
  } else {
    hilog.info(0x0000, 'testTag',
      'The current device does not support the invoking of the leadToTurnOffMinorsMode interface.');
  }
  ```
  ```
  function dealTurnOffAllError(error: BusinessError<Object>): void {
    hilog.error(0x0000, 'testTag', `Failed to leadToTurnOffMinorsMode. Code: ${error.code}, message: ${error.message}`);
  }
  ```

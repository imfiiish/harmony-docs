---
title: "Enabling the Youth Mode Within an App"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-app-turn-on-minorsprotection
fileName: account-app-turn-on-minorsprotection
lang: en
section: "Guides and API references > Guides > Application Services > Account Kit > Youth Mode > Synchronization of the Device's Youth Mode Status to an App"
updated: "2026-12-02 11:49:28"
---
# Enabling the Youth Mode Within an App

#### Use Cases

An app needs to provide an in-app entry point that guides users to enable the device's youth mode. When the device's youth mode is not enabled, the app can call the [leadToTurnOnMinorsMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-minorsprotection#leadtoturnonminorsmode) API to guide the user through setting up a parent verification password in order to enable the device's youth mode.

#### Service Process

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c5/v3/cu8tNMo0RLKwne77OJh2LA/en-us_image_0000002828550169.png?HW-CC-KV=V1&HW-CC-Date=20261205T130454Z&HW-CC-Expire=31536000000&HW-CC-Sign=416E37976AB577C3E9E01FF22BD4D4477485748FA1FDBFCAED134A0805ECE904)

The process is as follows:

1. When the user launches your app, the app subscribes to the [youth mode enable/disable event](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-notification-events#event-description-1) to detect changes in the device's youth mode status.
2. The app calls the [getMinorsProtectionInfoSync](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-minorsprotection#getminorsprotectioninfosync) or [getMinorsProtectionInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-minorsprotection#getminorsprotectioninfo) API to obtain the status of the device's youth mode. If the device's youth mode is not enabled, the app calls the [leadToTurnOnMinorsMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-minorsprotection#leadtoturnonminorsmode) API to guide the user to enable the device's youth mode. When the app receives the event that the device's youth mode has been enabled, the app needs to enable its own youth mode. If the API call result indicates that the device's youth mode is already enabled, the app will directly enable its own youth mode.

#### API Description

The following table describes the APIs for enabling the device's youth mode in an app. For details about more APIs and their usage, please refer to the [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-minorsprotection).

| API | Description |
| --- | --- |
| [getMinorsProtectionInfoSync](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-minorsprotection#getminorsprotectioninfosync)(): [MinorsProtectionInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-minorsprotection#minorsprotectioninfo) | Obtains the device's youth mode status and age group information in synchronous mode. |
| [getMinorsProtectionInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-minorsprotection#getminorsprotectioninfo)(): Promise<[MinorsProtectionInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-minorsprotection#minorsprotectioninfo)> | Obtains the device's youth mode status and age group information in asynchronous mode. |
| [leadToTurnOnMinorsMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-minorsprotection#leadtoturnonminorsmode)(context: [common.Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-common#context)): Promise<void> | Guides users to enable the device's youth mode. |

1. Calling [leadToTurnOnMinorsMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-minorsprotection#leadtoturnonminorsmode) to guide users to enable the device's youth mode is available only for HUAWEI IDs in the Chinese mainland. If a HUAWEI ID outside of the Chinese mainland is used, error code [1009900007](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-account-kit#section1009900007-unsupported-account) will be returned.
2. The [leadToTurnOnMinorsMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-minorsprotection#leadtoturnonminorsmode) API must be called within the lifecycle of a page or custom component.
3. When the device's youth mode is enabled and you choose to disable USB debugging, the developer debugging mode will be disabled. You can re-enable this function by doing as follows: (1) Go to **Settings** > **System & updates** > **Developer options**; (2) Tap **USB debugging**; (3) Enter the parental control password as prompted. USB debugging will be enabled once the password verification is successful.
4. If you find that the hilog in DevEco Studio is not restored to the state before the disconnection after USB debugging is enabled, run the **hdc shell hilog -G 16M** command to expand the hilog buffer. If the hilog still cannot be completely displayed, you can view the hilog locally. For more commands, see [hilog](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hilog).
5. When your app calls the API for enabling or disabling the device's youth mode, if the app needs to display a toast message or pop-up to notify the user that the device's youth mode has been enabled or disabled, the toast message or pop-up must be displayed through the **then** method of the API after its call is complete; otherwise, the toast message or pop-up may fail to be displayed because the system page is not completely closed.
6. If your app needs to frequently use the youth mode status or age group information, you are advised to cache the obtained result and subscribe to the [youth mode enable/disable event](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-notification-events#event-description-1) to update the youth mode status or age group. This avoids repeated API calls that result in longer latency.
7. When the device is powered on but not unlocked, the **minorsProtectionMode** field returned by the [getMinorsProtectionInfoSync](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-minorsprotection#getminorsprotectioninfosync) API is **false**.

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
3. If the device's youth mode is not enabled and the user manually enables the youth mode in your app, your app needs to call [leadToTurnOnMinorsMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-minorsprotection#leadtoturnonminorsmode) to guide the user to enable the device's youth mode. After the device's youth mode is enabled, your app will subscribe to the event indicating that the device's youth mode is enabled. You can call [getMinorsProtectionInfoSync](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-minorsprotection#getminorsprotectioninfosync) or [getMinorsProtectionInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-minorsprotection#getminorsprotectioninfo) to obtain the age group information of the device's youth mode, and then perform content rating based on the age group information. For details about the subscription procedure, see step 2 in the development procedure.
  ```
  // Check whether the current device supports this system capability.
  if (canIUse('SystemCapability.AuthenticationServices.HuaweiID.MinorsProtection')) {
    try {
      // Check whether the device's youth mode is supported.
      if (minorsProtection.supportMinorsMode()) {
        // The following provides only code snippets. Use it in the custom component instance and pass a valid context object.
        minorsProtection.leadToTurnOnMinorsMode(this.getUIContext().getHostContext())
          .then(() => {
            // The API call is complete. If a pop-up is needed, implement it here.
          })
          .catch((error: BusinessError<Object>) => {
            dealTurnOnAllError(error);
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
      'The current device does not support the invoking of the leadToTurnOnMinorsMode interface.');
  }
  ```
  ```
  function dealTurnOnAllError(error: BusinessError<Object>): void {
    hilog.error(0x0000, 'testTag', `Failed to leadToTurnOnMinorsMode. Code: ${error.code}, message: ${error.message}`);
  }
  ```

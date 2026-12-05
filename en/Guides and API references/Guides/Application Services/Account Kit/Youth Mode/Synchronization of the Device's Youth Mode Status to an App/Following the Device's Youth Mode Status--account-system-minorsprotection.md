---
title: "Following the Device's Youth Mode Status"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-system-minorsprotection
fileName: account-system-minorsprotection
lang: en
section: "Guides and API references > Guides > Application Services > Account Kit > Youth Mode > Synchronization of the Device's Youth Mode Status to an App"
updated: "2026-12-02 11:49:23"
---
# Following the Device's Youth Mode Status

#### Use Cases

An app can obtain the device's youth mode status through either of the following methods:

1. Check whether the device's youth mode is enabled: When the app starts, it can call the [getMinorsProtectionInfoSync](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-minorsprotection#getminorsprotectioninfosync) API to actively query the status of the device's youth mode. If the device's youth mode is enabled, the app should automatically enable its youth mode. If the device's youth mode is disabled, the app should automatically disable its youth mode.
2. Subscribe to [events indicating that the device's youth mode is enabled or disabled](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-notification-events#event-description-1) to detect its status: When the app process is running, it can subscribe to common events related to the device's youth mode. When the app receives an event indicating that the device's youth mode has been enabled or disabled, it can automatically switch its youth mode accordingly.

Both methods above must be implemented by the app. If you do not implement subscription to common events related to the device's youth mode, the app cannot detect changes to the device's youth mode in real time.

Example: When the app is in the foreground, if you have not implemented subscription to common events related to the device's youth mode, the app cannot detect changes to the device's youth mode in real time after the user enables the youth mode on the device from the control panel.

#### Service Process

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c4/v3/wpxfVowWQK67q9inxciaXQ/en-us_image_0000002800110274.png?HW-CC-KV=V1&HW-CC-Date=20261205T130454Z&HW-CC-Expire=31536000000&HW-CC-Sign=447BD13653887E6E963F70B528FE480A8E44E7A778AD5597972479F0F383D5D0)

The process is as follows:

1. When the user launches your app, it subscribes to the [youth mode enable/disable event](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-notification-events#event-description-1) to detect changes in the device's youth mode status. If receiving a notification that the device's youth mode is enabled, the app will enable its own youth mode. If receiving a notification that the device's youth mode is disabled, the app will disable its own youth mode and display all content without age restrictions.
2. The app calls [getMinorsProtectionInfoSync](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-minorsprotection#getminorsprotectioninfosync) or [getMinorsProtectionInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-minorsprotection#getminorsprotectioninfo) to obtain the device's youth mode status and age group information. If the device's youth mode is not enabled, the app displays all content without age restrictions. If the device's youth mode is already enabled, the app enables its own youth mode and displays age-appropriate content based on the returned age group information.

#### API Description

The table below lists the APIs that an app uses to follow the device's youth mode status. For details, please refer to the [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-minorsprotection).

| API | Description |
| --- | --- |
| [getMinorsProtectionInfoSync](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-minorsprotection#getminorsprotectioninfosync)(): [MinorsProtectionInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-minorsprotection#minorsprotectioninfo) | Obtains the device's youth mode status and age group information in synchronous mode. |
| [getMinorsProtectionInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-minorsprotection#getminorsprotectioninfo)(): Promise<[MinorsProtectionInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-minorsprotection#minorsprotectioninfo)> | Obtains the device's youth mode status and age group information in asynchronous mode. |

1. When the device's youth mode is enabled and you choose to disable USB debugging, the developer debugging mode will be disabled. You can re-enable this function by doing as follows: (1) Go to **Settings** > **System & updates** > **Developer options**; (2) Tap **USB debugging**; (3) Enter the parental control password as prompted. USB debugging will be enabled once the password verification is successful.
2. After USB debugging is enabled, if you find that the hilog in DevEco Studio is not restored to the state before the unavailability of USB debugging, run the **hdc shell hilog -G 16M** command to expand the hilog buffer. If the hilog still cannot be completely displayed, you can view the hilog locally. For more commands, see [hilog](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hilog).
3. If your app needs to frequently use the device's youth mode status or age group information, you are advised to cache the obtained result and subscribe to [youth mode enable and disable events](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-notification-events#event-description-1) to update the device's youth mode status or age group. This avoids repeated API calls that result in performance loss.
4. When the device is powered on but remains locked, the **minorsProtectionMode** field returned by the [getMinorsProtectionInfoSync](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-minorsprotection#getminorsprotectioninfosync) API is **false**.

#### Prerequisites

Configure signing information in automatic signing mode by referring to [Configuring Signing Information and Adding a Fingerprint](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-sign-fingerprints). Note that this API does not require configuration of the public key fingerprint or client ID, and it does not require any additional scope or permission either.

#### Development Procedure

1. Import the [minorsProtection](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-minorsprotection) module and related common modules.
  ```
  import { minorsProtection } from '@kit.AccountKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  import { BusinessError, commonEventManager } from '@kit.BasicServicesKit';
  ```
2. Create a subscriber to subscribe to the event that the device's youth mode is enabled or disabled. It is recommended that this API be called in the [onCreate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiability#oncreate) lifecycle of an app's ability. For details about the sample code, see [Development Procedure](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-notification-events#development-procedure-1).
3. Choose the synchronous or asynchronous method to obtain the device's youth mode status and age group information. If the app needs to get results immediately, the synchronous method is recommended. If the app needs to call the API in a non-blocking manner, the method of asynchronous callback using a promise is recommended. You are advised to call the API in the [aboutToAppear](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-custom-component-lifecycle#abouttoappear) lifecycle of a custom component or the [onCreate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiability#oncreate) lifecycle of an app's ability. If your app needs to frequently use the youth mode status or age group information, you are advised to cache the obtained result and subscribe to [device's youth mode enable/disable event](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-notification-events#event-description-1) to update the youth mode status or age group.
  - Call [getMinorsProtectionInfoSync](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-minorsprotection#getminorsprotectioninfosync) to obtain the device's youth mode status and age group information in synchronous mode.
    ```
    // Check whether the current device supports this system capability.
    if (canIUse('SystemCapability.AuthenticationServices.HuaweiID.MinorsProtection')) {
      try {
        // Check whether the device's youth mode is supported.
        if (minorsProtection.supportMinorsMode()) {
          const minorsProtectionInfo: minorsProtection.MinorsProtectionInfo =
            minorsProtection.getMinorsProtectionInfoSync();
          // Obtain the device's youth mode status.
          const minorsProtectionMode: boolean = minorsProtectionInfo.minorsProtectionMode;
          // If your app frequently uses the device's youth mode status, cache the obtained status.
          hilog.info(0x0000, 'testTag',
            `Succeeded in getting minorsProtectionMode is: ${minorsProtectionMode.valueOf()}`);
          // The device's youth mode has been enabled. Obtain the age group information.
          // ...
          if (minorsProtectionMode) {
            const ageGroup: minorsProtection.AgeGroup | undefined = minorsProtectionInfo.ageGroup;
            if (ageGroup) {
              hilog.info(0x0000, 'testTag', `Succeeded in getting lowerAge is: ${ageGroup.lowerAge}`);
              hilog.info(0x0000, 'testTag', `Succeeded in getting upperAge is: ${ageGroup.upperAge}`);
              // Refresh the content based on the age group. If your app frequently uses the age group information, cache the information.
              // ...
            }
          } else {
            // If the device's youth mode is not enabled, the app should follow the device's youth mode status and display all content without age restrictions.
            // ...
          }
        } else {
          hilog.info(0x0000, 'testTag',
            'The current device environment does not support the youth mode, please check the current device environment.');
        }
      } catch (error) {
        hilog.error(0x0000, 'testTag',
          `Failed to invoke supportMinorsMode or getMinorsProtectionInfoSync. errCode: ${error.code},
          errMessage: ${error.message}`);
      }
    } else {
      hilog.info(0x0000, 'testTag',
        'The current device does not support the invoking of the getMinorsProtectionInfoSync interface.');
    }
    ```
  - Call [getMinorsProtectionInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-minorsprotection#getminorsprotectioninfo) to obtain the device's youth mode status and age group information through asynchronous callback using a promise.
    ```
    // Check whether the current device supports this system capability.
    if (canIUse('SystemCapability.AuthenticationServices.HuaweiID.MinorsProtection')) {
      try {
        // Check whether the device's youth mode is supported.
        if (minorsProtection.supportMinorsMode()) {
          minorsProtection.getMinorsProtectionInfo()
            .then((minorsProtectionInfo: minorsProtection.MinorsProtectionInfo) => {
              // Obtain the device's youth mode status.
              const minorsProtectionMode: boolean = minorsProtectionInfo.minorsProtectionMode;
              // If your app frequently uses the device's youth mode status, cache the obtained status.
              hilog.info(0x0000, 'testTag',
                `Succeeded in getting minorsProtectionMode is: ${minorsProtectionMode.valueOf()}`);
              // The device's youth mode has been enabled. Obtain the age group information.
              if (minorsProtectionMode) {
                const ageGroup: minorsProtection.AgeGroup | undefined = minorsProtectionInfo.ageGroup;
                if (ageGroup) {
                  hilog.info(0x0000, 'testTag', `Succeeded in getting lowerAge is: ${ageGroup.lowerAge}`);
                  hilog.info(0x0000, 'testTag', `Succeeded in getting upperAge is: ${ageGroup.upperAge}`);
                  // Refresh the content based on the age group. If your app frequently uses the age group information, cache the information.
                }
              } else {
                // If the device's youth mode is not enabled, the app should follow the device's youth mode status and display all content without age restrictions.
              }
            })
            .catch((error: BusinessError<Object>) => {
              dealGetMinorsInfoAllError(error);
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
        'The current device does not support the invoking of the getMinorsProtectionInfo interface.');
    }
    ```
    ```
    function dealGetMinorsInfoAllError(error: BusinessError<Object>): void {
      hilog.error(0x0000, 'testTag', `Failed to getMinorsProtectionInfo. Code: ${error.code}, message: ${error.message}`);
    }
    ```

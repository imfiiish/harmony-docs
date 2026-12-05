---
title: "Following the Device's Youth Mode Status"
source: https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/account-system-atomic-minorsprotection
fileName: account-system-atomic-minorsprotection
lang: en
section: "Development and testing > Atomic service development > Guides > Developing an Atomic Service with ArkTS > Atomic Service Development > Operations Fulfillment Capability Development > Account > Youth Mode > Synchronization of the Device's Youth Mode Status to an Atomic Service"
updated: "2026-11-19 02:50:32"
---
# Following the Device's Youth Mode Status

#### Use Cases

An atomic service can obtain the device's youth mode status in either of the following ways:

1. Querying the device's youth mode status: Upon atomic service launch, the [getMinorsProtectionInfoSync](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-minorsprotection#getminorsprotectioninfosync) API can be called to proactively query the device's youth mode status. If the status is on, the atomic service automatically enables its youth mode; if the status is off, the atomic service automatically disables its youth mode.
2. Subscribing to [youth mode enabling and disabling events](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/account-guide-atomic-notification-events#event-description): When the atomic service is running, it can subscribe to the device's youth mode–related common events. Upon receiving a notification that the device's youth mode has been enabled or disabled, the atomic service can automatically switch its youth mode status accordingly.

Both of these methods require you to implement the functionality within an atomic service. For example, if you do not implement subscriptions to common events related to the device's youth mode status, the atomic service will be unable to detect real-time changes to the device's youth mode.

When an atomic service is in the foreground and you have not implemented subscriptions to common events related to the device's youth mode status, the atomic service cannot detect real-time changes to the device's youth mode when a user enables it from the control panel.

#### Service Process

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3/v3/lsgvqwhoS_S5R3RtwKOtaw/en-us_image_0000002787027464.png?HW-CC-KV=V1&HW-CC-Date=20261205T130653Z&HW-CC-Expire=31536000000&HW-CC-Sign=75404880935EA1656D82B63ED1BEBCB69842B503E0B9484224209FADD2DEA61C)

Process description:

1. When the user launches your atomic service, the atomic service subscribes to [youth mode enabling and disabling events](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/account-guide-atomic-notification-events#event-description) to detect changes in the device's youth mode status. Upon receiving a notification that the device's youth mode is enabled, the atomic service will enable its own youth mode. Upon receiving a notification that the device's youth mode is disabled, the atomic service will disable its own youth mode and display all content without age restrictions.
2. The atomic service calls [getMinorsProtectionInfoSync](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-minorsprotection#getminorsprotectioninfosync) or [getMinorsProtectionInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-minorsprotection#getminorsprotectioninfo) to obtain the device's youth mode status and age group information. If the device's youth mode is not enabled, the atomic service displays all content without age restrictions. If the device's youth mode is already enabled, the atomic service enables its own youth mode and displays age-appropriate content based on the returned age group information.

#### API Description

The table below lists the APIs that an atomic service uses to follow the device's youth mode status. For details, please refer to the [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-minorsprotection).

| API | Description |
| --- | --- |
| [getMinorsProtectionInfoSync](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-minorsprotection#getminorsprotectioninfosync)(): [MinorsProtectionInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-minorsprotection#minorsprotectioninfo) | Obtains the device's youth mode status and age group information in synchronous mode. |
| [getMinorsProtectionInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-minorsprotection#getminorsprotectioninfo)(): Promise<[MinorsProtectionInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-minorsprotection#minorsprotectioninfo)> | Obtains the device's youth mode status and age group information in asynchronous mode. |

1. When the device's youth mode is enabled and you choose to disable USB debugging, the developer debugging mode will be disabled. You can re-enable this function by doing as follows: (1) Go to **Settings** > **System & updates** > **Developer options**; (2) Tap **USB debugging**; (3) Enter the parental control password as prompted. USB debugging will be enabled once the password verification is successful.
2. If you find that the hilog in DevEco Studio is not restored to the state before the disconnection after USB debugging is enabled, run the **hdc shell hilog -G 16M** command to expand the hilog buffer. If the hilog still cannot be completely displayed, you can view the hilog locally. For more commands, see [hilog](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hilog).
3. If your atomic service needs to frequently use the device's youth mode status or age group information, you are advised to cache the obtained result and subscribe to [youth mode enabling and disabling events](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/account-guide-atomic-notification-events#event-description) to update the device's youth mode status or age group. This avoids repeated API calls that result in performance loss.
4. When the device is powered on but not unlocked, the **minorsProtectionMode** field returned by the [getMinorsProtectionInfoSync](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-minorsprotection#getminorsprotectioninfosync) API is **false**.

#### Prerequisites

Configure signing information in automatic signing mode by referring to [Configuring Signing Information and Adding a Fingerprint](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/account-atomic-sign-fingerprints). Note that this API does not require configuration of the public key fingerprint or client ID, and it does not require any additional scope or permission either.

#### Development Procedure

1. Import the [minorsProtection](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-minorsprotection) module and related common modules.
  ```
  import { minorsProtection } from '@kit.AccountKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  import { BusinessError, commonEventManager } from '@kit.BasicServicesKit';
  ```
2. Create a subscriber to subscribe to the event that the device's youth mode is enabled or disabled. You are advised to call this method in the [onCreate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiability#oncreate) lifecycle of an atomic service ability. For details about the sample code, see [Development Procedure](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/account-guide-atomic-notification-events#development-procedure).
3. Choose the synchronous or asynchronous method to obtain the device's youth mode status and age group information. If the atomic service needs to get results immediately, the synchronous method is recommended. If the atomic service needs to call the API in a non-blocking manner, the method of asynchronous callback using a promise is recommended. You are advised to call the API in the [aboutToAppear](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-custom-component-lifecycle#abouttoappear) lifecycle of a custom component or the [onCreate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiability#oncreate) lifecycle of an atomic service's ability. If you need to frequently use the device's youth mode status or age group information, you are advised to cache the obtained result and subscribe to [youth mode enabling and disabling events](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/account-guide-atomic-notification-events#event-description) to update the device's youth mode status or age group.
  - Call [getMinorsProtectionInfoSync](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-minorsprotection#getminorsprotectioninfosync) to obtain the device's youth mode status and age group information in synchronous mode.
    ```
    // Check whether the current device supports this system capability.
    if (canIUse('SystemCapability.AuthenticationServices.HuaweiID.MinorsProtection')) {
      try {
        // Check whether the device's youth mode is supported.
        if (minorsProtection.supportMinorsMode()) {
          const minorsProtectionInfo: minorsProtection.MinorsProtectionInfo =
            minorsProtection.getMinorsProtectionInfoSync();
          // The atomic service obtains the device's youth mode status.
          const minorsProtectionMode: boolean = minorsProtectionInfo.minorsProtectionMode;
          // If your atomic service frequently uses the device's youth mode status, cache the obtained status.
          hilog.info(0x0000, 'testTag',
            `Succeeded in getting minorsProtectionMode is: ${minorsProtectionMode.valueOf()}`);
          // The device's youth mode has been enabled. Obtain the age group information.
          if (minorsProtectionMode) {
            const ageGroup: minorsProtection.AgeGroup | undefined = minorsProtectionInfo.ageGroup;
            if (ageGroup) {
              hilog.info(0x0000, 'testTag', `Succeeded in getting lowerAge is: ${ageGroup.lowerAge}`);
              hilog.info(0x0000, 'testTag', `Succeeded in getting upperAge is: ${ageGroup.upperAge}`);
              // Refresh the content based on the age group. If your atomic service frequently uses the age group information, cache the information.
            }
          } else {
            // The device's youth mode is not enabled. The atomic service should follow the device's youth mode status and display all content without age restrictions.
          }
        } else {
          hilog.info(0x0000, 'testTag',
            'The current device environment does not support the youth mode, please check the current device environment.');
        }
      } catch (error) {
        hilog.error(0x0000, 'testTag',
          `Failed to invoke supportMinorsMode or getMinorsProtectionInfoSync. errCode: ${error.code}, errMessage: ${error.message}`);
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
              // The atomic service obtains the device's youth mode status.
              const minorsProtectionMode: boolean = minorsProtectionInfo.minorsProtectionMode;
              // If your atomic service frequently uses the device's youth mode status, cache the obtained status.
              hilog.info(0x0000, 'testTag',
                `Succeeded in getting minorsProtectionMode is: ${minorsProtectionMode.valueOf()}`);
              // The device's youth mode has been enabled. Obtain the age group information.
              if (minorsProtectionMode) {
                const ageGroup: minorsProtection.AgeGroup | undefined = minorsProtectionInfo.ageGroup;
                if (ageGroup) {
                  hilog.info(0x0000, 'testTag', `Succeeded in getting lowerAge is: ${ageGroup.lowerAge}`);
                  hilog.info(0x0000, 'testTag', `Succeeded in getting upperAge is: ${ageGroup.upperAge}`);
                  // Refresh the content based on the age group. If your atomic service frequently uses the age group information, cache the information.
                }
              } else {
                // The device's youth mode is not enabled. The atomic service should follow the device's youth mode status and display all content without age restrictions.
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

---
title: "Enabling the Youth Mode Within the Atomic Service"
source: https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/account-atomic-turn-on-minorsprotection
fileName: account-atomic-turn-on-minorsprotection
lang: en
section: "Development and testing > Atomic service development > Guides > Developing an Atomic Service with ArkTS > Atomic Service Development > Operations Fulfillment Capability Development > Account > Youth Mode > Synchronization of the Device's Youth Mode Status to an Atomic Service"
updated: "2026-11-19 02:50:33"
---
# Enabling the Youth Mode Within the Atomic Service

#### Use Cases

Implement a prompt that guides users to enable the device's youth mode. If the device's youth mode is not enabled, users can enable it directly from within the atomic service.

The atomic service can call the [leadToTurnOnMinorsMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-minorsprotection#leadtoturnonminorsmode) API for guiding users to enable the device's youth mode and set a parent identity verification password.

#### Service Process

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/20/v3/J3Pvqks8ScaAzT_Yg3BLyQ/en-us_image_0000002816266859.png?HW-CC-KV=V1&HW-CC-Date=20261205T130653Z&HW-CC-Expire=31536000000&HW-CC-Sign=5D4A3E2AA90708BD6A2249618E8B5961CAE424D44FF3E8BAD808D08BCBBA63C8)

Process description:

1. When the user launches your atomic service, the atomic service subscribes to [youth mode enabling and disabling events](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/account-guide-atomic-notification-events#event-description) to detect changes in the device's youth mode status.
2. The atomic service calls [getMinorsProtectionInfoSync](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-minorsprotection#getminorsprotectioninfosync) or [getMinorsProtectionInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-minorsprotection#getminorsprotectioninfo) to obtain the device's youth mode status. If the device's youth mode is disabled, the atomic service calls [leadToTurnOnMinorsMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-minorsprotection#leadtoturnonminorsmode) to guide the user to enable it and then enables its own youth mode after receiving a notification that the device's youth mode has been enabled. If the device's youth mode is enabled, your atomic service needs to enable its own youth mode.

#### API Description

The table below lists the APIs for enabling the device's youth mode within your atomic service. For details, please refer to the [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-minorsprotection).

| API | Description |
| --- | --- |
| [getMinorsProtectionInfoSync](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-minorsprotection#getminorsprotectioninfosync)(): [MinorsProtectionInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-minorsprotection#minorsprotectioninfo) | Obtains the device's youth mode status and age group information in synchronous mode. |
| [getMinorsProtectionInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-minorsprotection#getminorsprotectioninfo)(): Promise<[MinorsProtectionInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-minorsprotection#minorsprotectioninfo)> | Obtains the device's youth mode status and age group information in asynchronous mode. |
| [leadToTurnOnMinorsMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-minorsprotection#leadtoturnonminorsmode)(context: [common.Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-common#context)): Promise<void> | Guides users to enable the device's youth mode. |

1. Calling [leadToTurnOnMinorsMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-minorsprotection#leadtoturnonminorsmode) to guide users to enable the device's youth mode is available only for HUAWEI IDs in the Chinese mainland. If a HUAWEI ID outside of the Chinese mainland is used, error code [1009900007](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-account-kit#section1009900007-unsupported-account) will be returned.
2. The [leadToTurnOnMinorsMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-minorsprotection#leadtoturnonminorsmode) API must be called within the lifecycle of a page or custom component.
3. When the device's youth mode is enabled and you choose to disable USB debugging, the developer debugging mode will be disabled. You can re-enable this function by doing as follows: (1) Go to **Settings** > **System & updates** > **Developer options**; (2) Tap **USB debugging**; (3) Enter the parental control password as prompted. USB debugging will be enabled once the password verification is successful.
4. If you find that the hilog in DevEco Studio is not restored to the state before the disconnection after USB debugging is enabled, run the **hdc shell hilog -G 16M** command to expand the hilog buffer. If the hilog still cannot be completely displayed, you can view the hilog locally. For more commands, see [hilog](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hilog).
5. When your atomic service calls the API for enabling or disabling youth mode, if the atomic service needs to display a toast message or pop-up to notify the user that the youth mode has been enabled or disabled, the toast message or pop-up must be displayed through the **then** method of the API after its call is complete; otherwise, the toast message or pop-up may fail to be displayed because the system page is not completely closed.
6. If your atomic service needs to frequently use the device's youth mode status or age group information, you are advised to cache the obtained result and subscribe to [youth mode enabling and disabling events](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/account-guide-atomic-notification-events#event-description) to update the device's youth mode status or age group. This avoids repeated API calls that result in performance loss.
7. When the device is powered on but not unlocked, the **minorsProtectionMode** field returned by the [getMinorsProtectionInfoSync](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-minorsprotection#getminorsprotectioninfosync) API is **false**.

#### Prerequisites

Configure signing information in automatic signing mode by referring to [Configuring Signing Information and Adding a Fingerprint](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/account-atomic-sign-fingerprints). Note that this API does not require configuration of the public key fingerprint or client ID, and it does not require any additional scope or permission either.

#### Development Procedure

1. Import the [minorsProtection](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-minorsprotection) module and related common modules.
  ```
  import { minorsProtection } from '@kit.AccountKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  ```
2. Subscribe to the event that the device's youth mode is enabled or disabled and obtain the device's youth mode status and age group information by referring to [Development Procedure](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/account-system-atomic-minorsprotection#development-procedure).
3. When the device's youth mode is not enabled and the user wants to enable the atomic service's youth mode, the atomic service needs to call [leadToTurnOnMinorsMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-minorsprotection#leadtoturnonminorsmode) to guide the user step by step to enable the device's youth mode. After the device's youth mode is enabled, the atomic service receives the relevant event. You can call [getMinorsProtectionInfoSync](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-minorsprotection#getminorsprotectioninfosync) or [getMinorsProtectionInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-minorsprotection#getminorsprotectioninfo) to obtain the age group information and show age-appropriate content. For the procedure of common event subscription, refer to step 2.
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

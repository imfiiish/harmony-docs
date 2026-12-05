---
title: "Adjusting Youth Mode Settings"
source: https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/account-password-atomic-minorsprotection
fileName: account-password-atomic-minorsprotection
lang: en
section: "Development and testing > Atomic service development > Guides > Developing an Atomic Service with ArkTS > Atomic Service Development > Operations Fulfillment Capability Development > Account > Youth Mode > Synchronization of the Device's Youth Mode Status to an Atomic Service"
updated: "2026-11-19 02:50:34"
---
# Adjusting Youth Mode Settings

#### Use Cases

The youth mode on a device is enabled and an atomic service synchronizes the device's youth mode status. In this case, a user wants to adjust youth mode settings such as content preferences and usage duration. The adjustments can be made only after the parental control password is verified.

An atomic service calls the [verifyMinorsProtectionCredential](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-minorsprotection#verifyminorsprotectioncredential) API for verifying the parent identity to show the password verification screen.

#### Service Process

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8d/v3/gYgZn1oyTuGP94yyIhzDTA/en-us_image_0000002787027466.png?HW-CC-KV=V1&HW-CC-Date=20261205T130653Z&HW-CC-Expire=31536000000&HW-CC-Sign=782DE6A55DF73F91D6B20AC0B546EBB041AC9E0C84805D4D6C68E1BF342211DB)

Process description:

1. When the user launches your atomic service, the atomic service subscribes to [youth mode enabling and disabling events](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/account-guide-atomic-notification-events#event-description) to detect changes in the device's youth mode status. You can call [getMinorsProtectionInfoSync](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-minorsprotection#getminorsprotectioninfosync) or [getMinorsProtectionInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-minorsprotection#getminorsprotectioninfo) to obtain the device's youth mode information.
2. When the device's youth mode is enabled and the user wants to adjust youth mode settings, the atomic service calls [verifyMinorsProtectionCredential](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-minorsprotection#verifyminorsprotectioncredential) to verify the parental control password. Upon a successful verification, youth mode settings can be adjusted for the atomic service.

#### API Description

The table below lists the APIs for verifying the parental control password. For details, please refer to [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-minorsprotection).

| API | Description |
| --- | --- |
| [getMinorsProtectionInfoSync](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-minorsprotection#getminorsprotectioninfosync)(): [MinorsProtectionInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-minorsprotection#minorsprotectioninfo) | Obtains the device's youth mode status and age group information in synchronous mode. |
| [getMinorsProtectionInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-minorsprotection#getminorsprotectioninfo)(): Promise<[MinorsProtectionInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-minorsprotection#minorsprotectioninfo)> | Obtains the device's youth mode status and age group information in asynchronous mode. |
| [verifyMinorsProtectionCredential](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-minorsprotection#verifyminorsprotectioncredential)(context: [common.Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-common#context)): Promise<boolean> | Shows the screen for verifying the parental control password in device's youth mode. |

1. The [verifyMinorsProtectionCredential](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-minorsprotection#verifyminorsprotectioncredential) API must be called within the lifecycle of a page or custom component. Otherwise, error code [401](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal#section401-parameter-check-failed) will be returned. A prerequisite for calling this API is that the device's youth mode is enabled. Calling this API when the device's youth mode is not enabled will result in error code [1009900002](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-account-kit#section1009900002-youth-mode-not-enabled).
2. When the device's youth mode is enabled and you choose to disable USB debugging, the developer debugging mode will be disabled. You can re-enable this function by doing as follows: (1) Go to **Settings** > **System & updates** > **Developer options**; (2) Tap **USB debugging**; (3) Enter the parental control password as prompted. USB debugging will be enabled once the password verification is successful.
3. If you find that the hilog in DevEco Studio is not restored to the state before the disconnection after USB debugging is enabled, run the **hdc shell hilog -G 16M** command to expand the hilog buffer. If the hilog still cannot be completely displayed, you can view the hilog locally. For more commands, see [hilog](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hilog).
4. If your atomic service needs to frequently use the device's youth mode status or age group information, you are advised to cache the obtained result and subscribe to [youth mode enabling and disabling events](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/account-guide-atomic-notification-events#event-description) to update the device's youth mode status or age group. This avoids repeated API calls that result in performance loss.
5. When the device is powered on but not unlocked, the **minorsProtectionMode** field returned by the [getMinorsProtectionInfoSync](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-minorsprotection#getminorsprotectioninfosync) API is **false**.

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
3. When the device's youth mode is enabled, to adjust youth mode settings in the atomic service, it calls [verifyMinorsProtectionCredential](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-minorsprotection#verifyminorsprotectioncredential) to verify the parental control password. The adjustments are allowed only after the verification is successful.
  ```
  // Check whether the current device supports this system capability.
  if (canIUse('SystemCapability.AuthenticationServices.HuaweiID.MinorsProtection')) {
    try {
      // Check whether the device's youth mode is supported.
      if (minorsProtection.supportMinorsMode()) {
        // The following provides only code snippets. Use it in the custom component instance and pass a valid context object.
        minorsProtection.verifyMinorsProtectionCredential(this.getUIContext().getHostContext())
          .then((result: boolean) => {
            hilog.info(0x0000, 'testTag', `Succeeded in getting verify result is: ${result.valueOf()}`);
            // Check whether the password verification is successful and execute the subsequent process accordingly.
          })
          .catch((error: BusinessError<Object>) => {
            dealVerifyAllError(error);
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
      'The current device does not support the invoking of the verifyMinorsProtectionCredential interface.');
  }
  ```
  ```
  function dealVerifyAllError(error: BusinessError<Object>): void {
    hilog.error(0x0000, 'testTag', `Failed to verify. Code: ${error.code}, message: ${error.message}`);
  }
  ```

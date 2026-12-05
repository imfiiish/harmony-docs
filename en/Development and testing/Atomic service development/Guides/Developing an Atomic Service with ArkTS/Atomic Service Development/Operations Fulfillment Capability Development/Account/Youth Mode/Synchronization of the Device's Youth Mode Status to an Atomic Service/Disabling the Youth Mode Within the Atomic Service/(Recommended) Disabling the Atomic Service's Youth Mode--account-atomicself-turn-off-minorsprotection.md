---
title: "(Recommended) Disabling the Atomic Service's Youth Mode"
source: https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/account-atomicself-turn-off-minorsprotection
fileName: account-atomicself-turn-off-minorsprotection
lang: en
section: "Development and testing > Atomic service development > Guides > Developing an Atomic Service with ArkTS > Atomic Service Development > Operations Fulfillment Capability Development > Account > Youth Mode > Synchronization of the Device's Youth Mode Status to an Atomic Service > Disabling the Youth Mode Within the Atomic Service"
updated: "2026-11-19 02:50:34"
---
# (Recommended) Disabling the Atomic Service's Youth Mode

#### Use Cases

While the device's youth mode is enabled, users want to separately disable the atomic service's youth mode, with the device's youth mode remaining turned on.

To separately disable the atomic service's youth mode, the atomic service calls the [verifyMinorsProtectionCredential](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-minorsprotection#verifyminorsprotectioncredential) API for parent identity verification. Once the verification is successful, the atomic service's youth mode will be disabled.

Compared with disabling the device's youth mode, separately disabling the atomic service's youth mode is recommended and easier to operate. The operation of separately disabling the atomic service's youth mode needs to be recorded on the atomic service side, such as through **userTurnOffFlag**, to facilitate subsequent possible synchronizations with the device's youth mode status. When the atomic service is restarted:

1. If the atomic service finds that the value of **userTurnOffFlag** is **True**, it needs to keep the youth mode disabled.
2. If the atomic service finds that the value of **userTurnOffFlag** is **False**, it needs to associate with the system.

It is recommended that your atomic service show a prompt telling users that only the atomic service's youth mode is disabled and the device's youth mode is still enabled.

#### Service Process

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/97/v3/yV23HEDBRMm6kpw-Rcl1hQ/en-us_image_0000002816146937.png?HW-CC-KV=V1&HW-CC-Date=20261205T130653Z&HW-CC-Expire=31536000000&HW-CC-Sign=91339B7913D44459E21B2779971F77CA8EF0BE3CE77E0E537CACB3944533C35A)

Process description:

1. When the user launches your atomic service, the atomic service subscribes to [youth mode enabling and disabling events](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/account-guide-atomic-notification-events#event-description) to detect changes in the device's youth mode status. You can call [getMinorsProtectionInfoSync](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-minorsprotection#getminorsprotectioninfosync) or [getMinorsProtectionInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-minorsprotection#getminorsprotectioninfo) to obtain the device's youth mode information. If the device's youth mode is not enabled, set the flag indicating that the mode is disabled separately to false.
2. When the device's youth mode is enabled and the user wants to disable the atomic service's youth mode, the atomic service calls [verifyMinorsProtectionCredential](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-minorsprotection#verifyminorsprotectioncredential) to verify the parental control password. Once the verification is successful, the atomic service's youth mode will be disabled and the flag of separately disabling the atomic service's youth mode is set to **true**.

#### API Description

The table below lists the APIs for disabling the youth mode within your atomic service. For details, please refer to the [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-minorsprotection).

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
2. Subscribe to the event that the device's youth mode is enabled or disabled and obtain the device's youth mode status and age group information by referring to [Development Procedure](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/account-system-atomic-minorsprotection#development-procedure). When the query result is that the device's youth mode is disabled or the system-youth-mode-off event is received, set the flag of separately disabling the atomic service's youth mode to **false**.
3. If the device's youth mode is enabled and you want to separately disabling the atomic service's youth mode, call [verifyMinorsProtectionCredential](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-minorsprotection#verifyminorsprotectioncredential) to show the screen for verifying the parental control password. Once the verification is successful, the atomic service's youth mode will be disabled and the flag of separately disabling the atomic service's youth mode is set to **true**.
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
            // Get the verification result and determine the subsequent execution according to the result. Once the verification is successful, the atomic service's youth mode will be disabled and the flag of separately disabling the atomic service's youth mode is set to **true**. This flag needs to be cached.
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

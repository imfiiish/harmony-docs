---
title: "@hms.core.account.minorsProtection (Youth Mode)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-minorsprotection
fileName: account-api-minorsprotection
lang: en
section: "Guides and API references > API references > Application Services > Account Kit > ArkTS APIs"
updated: "2026-12-02 11:55:02"
---
# @hms.core.account.minorsProtection (Youth Mode)

#### Module Overview

The **@hms.core.account.minorsProtection** module provides Account Kit's capabilities related to the youth mode, which support the collaboration between your app and the device on the youth mode status to deliver network protection for minors. With these capabilities, your app can quickly and automatically change the youth mode status, simplifying the operations of parents and providing a safe and healthy online environment for minors.

The capabilities related to the youth mode provided by this module are as follows:

- [Checking whether the youth mode is supported](#checking-whether-the-youth-mode-is-supported): You can check whether the current HUAWEI ID and system user space support the youth mode.
- [Obtaining the device's youth mode status and age group information](#obtaining-the-devices-youth-mode-status-and-age-group-information): You can obtain the device's current youth mode status and age group information to enable or disable the youth mode of your app for displaying age-appropriate content.
- [Enabling/Disabling the device's youth mode](#enablingdisabling-the-devices-youth-mode): You can launch the guide screen for enabling or disabling the youth mode and instruct users to enable the device's youth mode.
- [Verifying the password for the device's youth mode](#verifying-the-password-for-the-devices-youth-mode): When the device's youth mode is enabled, you can launch the youth mode password verification screen to verify the parental identity. While enabling the device's youth mode, parents are prompted to set a six-digit password as a credential to control the device's youth mode status. Once the device's youth mode is enabled, you can call the API for verifying the parental identity as needed.

#### Basic Concepts

- Minors
  Minors in this section refer to citizens under the age of 18 in the Chinese mainland.
- Age-appropriate apps
  An age-appropriate app, as defined by HUAWEI AppGallery, is one whose age rating is at or below the age of an underage user. Examples:
  1. An app rated 12+ on HUAWEI AppGallery is considered age-appropriate for a 13-year-old user, since the user meets the minimum age requirement.
  2. An app rated 18+ on HUAWEI AppGallery is not age-appropriate for a 7-year-old user.
- Restrictions after the device's youth mode is enabled
  1. Usage time limit: For minors aged 16 or above but under 18, the default daily usage duration is 2 hours. For those younger than 16, the default duration is 1 hour.
  2. App installation restrictions: By default, only age-appropriate apps can be installed.
  3. App access restrictions: By default, only apps that have integrated the youth mode–related capabilities and have the minors_mode value configured as 1 are permitted to open (game-type apps must also meet age-appropriate requirements). Parents can grant one-time exemptions for specific apps to be used.
  4. Content access restrictions: Apps integrated with the youth mode–related capabilities will follow the youth mode status on the device by default and display age-appropriate content within the apps.
  5. Restrictions on other system functions: Certain system functions will be limited, including app uninstallation and updates, HUAWEI ID sign-out, and USB debugging. For a full rundown of these restrictions, go to Settings > Digital Balance.
- Mobile guardian
  The **Mobile guardian** switch is provided under **Settings** > **HUAWEI ID** > **Family Sharing**. Once the **Mobile guardian** switch is turned on, the youth mode on the minor's device will be automatically disabled.

#### Checking Whether the Youth Mode Is Supported

The **@hms.core.account.minorsProtection** module provides the capability of checking whether the youth mode is supported. You can call the [supportMinorsMode](#supportminorsmode) API to perform the check. If the HUAWEI ID currently signed in is not registered in the Chinese mainland, or if PrivateSpace is active, the youth mode is not supported.

#### Obtaining the Device's Youth Mode Status and Age Group Information

The **@hms.core.account.minorsProtection** module provides the capability of obtaining the device's youth mode status and age group information. You can call the [getMinorsProtectionInfo](#getminorsprotectioninfo) or [getMinorsProtectionInfoSync](#getminorsprotectioninfosync) API to proactively query the device's youth mode status and determine whether to enable the youth mode for your app.

When the device's youth mode is enabled, you can obtain the age group to which a minor user belongs, and provide age-appropriate content and services accordingly. Currently, the age groups are categorized as follows:

- Under 3 years old
- 3 years old or above but under 8 years old
- 8 years old or above but under 12 years old
- 12 years old or above but under 16 years old
- 16 years old or above but under 18 years old

#### Enabling/Disabling the Device's Youth Mode

The **@hms.core.account.minorsProtection** module provides the capability of enabling or disabling the device's youth mode. You can call the [leadToTurnOnMinorsMode](#leadtoturnonminorsmode) or [leadToTurnOffMinorsMode](#leadtoturnoffminorsmode) API to launch the guide screen, where users can enable or disable the youth mode.

#### Verifying the Password for the Device's Youth Mode

The **@hms.core.account.minorsProtection** module provides the parental identity verification capability. When enabling the device's youth mode, parents are prompted to set a six-digit password as a credential to control the device's youth mode status. Once the youth mode is enabled, you can call the [verifyMinorsProtectionCredential](#verifyminorsprotectioncredential) API to launch the device's youth mode password verification screen. After the correct six-digit password is entered, a success result indicating that the parental identity verification is passed will be returned, and then the settings such as the app usage duration limit and content preferences can be adjusted.

**Since:** 5.0.0(12)

#### Modules to Import

```
import { minorsProtection } from '@kit.AccountKit';
```

#### MinorsProtectionInfo

Defines the youth mode information. It is the return value of the [getMinorsProtectionInfo](#getminorsprotectioninfo) and [getMinorsProtectionInfoSync](#getminorsprotectioninfosync) APIs, containing the device's youth mode status and age group information.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 5.0.0(12).

**System capability:** SystemCapability.AuthenticationServices.HuaweiID.MinorsProtection

**Since:** 5.0.0(12)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| minorsProtectionMode | boolean | No | No | Indicates whether the device's youth mode is enabled. **true**: yes **false**: no |
| ageGroup | [AgeGroup](#agegroup) | No | Yes | Age group information. **NOTE** 1. This field is returned only when the youth mode is enabled. 2. If the youth mode is enabled and a child account (below 14 years old) in the Chinese mainland is signed in, the age group information may be returned as **[0,3)**, **[3,8)**, **[8,12)**, or **[12,16)**. For example, for a 4-year-old child account, the returned age group is **[3,8)**; for a 9-year-old child account, the returned age group is **[8,12)**. 3. If the youth mode is enabled and a non-child account in the Chinese mainland is signed in, the age group information may be returned as **[0,3)**, **[3,8)**, **[8,12)**, **[12,16)**, or **[16,18)**. For example, if a 13-year-old temporary user account is created, the returned age group is **[12,16)**; if a 17-year-old temporary user account is created, the returned age group is **[16,18)**. |

#### AgeGroup

Defines the age group information, including the minimum age and maximum age of an age group. You can display appropriate content based on age group information. The age groups are as follows (in years): **[0,3)**, **[3,8)**, **[8,12)**, **[12,16)**, and **[16,18)**.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 5.0.0(12).

**System capability:** SystemCapability.AuthenticationServices.HuaweiID.MinorsProtection

**Since:** 5.0.0(12)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| lowerAge | number | No | No | Minimum age (inclusive) of an age group, in years. **Note:** The value can be **0**, **3**, **8**, **12**, or **16**. |
| upperAge | number | No | No | Maximum age (exclusive) of an age group, in years. **Note:** The value can be **3**, **8**, **12**, **16**, or **18**. |

#### MinorsModeErrorCode

Enumerates error codes related to the youth mode provided by Account Kit.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 5.0.0(12).

**System capability:** SystemCapability.AuthenticationServices.HuaweiID.MinorsProtection

**Since:** 5.0.0(12)

| **Name** | **Value** | **Description** |
| --- | --- | --- |
| MINORS_MODE_NOT_ENABLED | [1009900002](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-account-kit#section1009900002-youth-mode-not-enabled) | The youth mode is not enabled. |
| USER_CANCELED | [1009900003](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-account-kit#section1009900003-operation-canceled-by-user) | The user canceled the operation. |
| MINORS_MODE_ALREADY_ON | [1009900005](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-account-kit#section1009900005-youth-mode-already-enabled) | The youth mode is already enabled. |
| MINORS_MODE_ALREADY_OFF | [1009900006](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-account-kit#section1009900006-youth-mode-already-disabled) | The youth mode is already disabled. |
| UNSUPPORTED_ACCOUNT | [1009900007](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-account-kit#section1009900007-unsupported-account) | The account is not supported. |
| SERVICE_NOT_AVAILABLE | [1009900011](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-account-kit#section1009900011-service-unavailable) | Service unavailable. |

#### supportMinorsMode

supportMinorsMode(): boolean

Checks whether the device's youth mode is supported. You can call this API to check whether the current device environment supports the youth mode. This API returns the result synchronously.

If the HUAWEI ID currently signed in is not registered in the Chinese mainland, or if PrivateSpace is active, the youth mode is not supported.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 5.0.0(12).

**System capability:** SystemCapability.AuthenticationServices.HuaweiID.MinorsProtection

**Since:** 5.0.0(12)

**Returns**

| Type | Description |
| --- | --- |
| boolean | Indicates whether the device's youth mode is supported. **true**: yes **false**: no **Note:** When a HUAWEI ID outside the Chinese mainland is used or PrivateSpace is active, **false** is returned. In other scenarios, **true** is returned. |

**Error codes:**

For details about the error codes, please refer to [ArkTS Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-account-kit).

| ID | Error Message |
| --- | --- |
| [1001502009](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-account-kit#section1001502009-internal-error) | Internal error. |

**Example:**

```
import { minorsProtection } from '@kit.AccountKit';
import { hilog } from '@kit.PerformanceAnalysisKit';

try {
  const supportMinorsMode: boolean = minorsProtection.supportMinorsMode();
  hilog.info(0x0000, 'testTag', `Succeeded in getting supportMinorsMode is: ${supportMinorsMode}`);
} catch (error) {
  hilog.error(0x0000, 'testTag',
    `Failed to invoke supportMinorsMode. errCode: ${error.code}, errMessage: ${error.message}`);
}
```

#### getMinorsProtectionInfoSync

getMinorsProtectionInfoSync(): MinorsProtectionInfo

Obtains the device's youth mode status and age group information. Your app can enable or disable its youth mode according to the device's youth mode status and display appropriate content based on age group information. This API returns the result synchronously.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 5.0.0(12).

**System capability:** SystemCapability.AuthenticationServices.HuaweiID.MinorsProtection

**Since:** 5.0.0(12)

**Returns**

| Type | Description |
| --- | --- |
| [MinorsProtectionInfo](#minorsprotectioninfo) | [MinorsProtectionInfo](#minorsprotectioninfo) object, containing the device's youth mode status and the age group information. |

**Error codes:**

For details about the error codes, please refer to [ArkTS Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-account-kit).

| ID | Error Message |
| --- | --- |
| [1001502009](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-account-kit#section1001502009-internal-error) | Internal error. |

**Example:**

```
import { minorsProtection } from '@kit.AccountKit';
import { hilog } from '@kit.PerformanceAnalysisKit';

try {
  // Check whether the device's youth mode is supported.
  if (minorsProtection.supportMinorsMode()) {
    const minorsProtectionInfo: minorsProtection.MinorsProtectionInfo =
      minorsProtection.getMinorsProtectionInfoSync();
    // Obtain the youth mode status.
    const minorsProtectionMode: boolean = minorsProtectionInfo.minorsProtectionMode;
    // If your app frequently uses the device's youth mode status, cache the obtained status.
    hilog.info(0x0000, 'testTag',
      `Succeeded in getting minorsProtectionMode is: ${minorsProtectionMode}`);
    // The youth mode has been enabled. Obtain the age group information.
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
  } else {
    hilog.info(0x0000, 'testTag',
      'The current device environment does not support the youth mode, please check the current device environment.');
  }
} catch (error) {
  hilog.error(0x0000, 'testTag',
    `Failed to invoke supportMinorsMode or getMinorsProtectionInfoSync. errCode: ${error.code},
      errMessage: ${error.message}`);
}
```

#### getMinorsProtectionInfo

getMinorsProtectionInfo(): Promise<MinorsProtectionInfo>

Obtains the device's youth mode status and age group information. Your app can enable or disable its youth mode according to the device's youth mode status and display appropriate content based on age group information. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 5.0.0(12).

**System capability:** SystemCapability.AuthenticationServices.HuaweiID.MinorsProtection

**Since:** 5.0.0(12)

**Returns**

| Type | Description |
| --- | --- |
| Promise<[MinorsProtectionInfo](#minorsprotectioninfo)> | Promise used to return the [MinorsProtectionInfo](#minorsprotectioninfo) object, which contains the device's youth mode status and the age group information. |

**Error codes:**

For details about the error codes, please refer to [ArkTS Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-account-kit).

| ID | Error Message |
| --- | --- |
| [1001502009](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-account-kit#section1001502009-internal-error) | Internal error. |

**Example:**

```
import { minorsProtection } from '@kit.AccountKit';
import { hilog } from '@kit.PerformanceAnalysisKit';
import { BusinessError } from '@kit.BasicServicesKit';

try {
  // Check whether the device's youth mode is supported.
  if (minorsProtection.supportMinorsMode()) {
    minorsProtection.getMinorsProtectionInfo()
      .then((minorsProtectionInfo: minorsProtection.MinorsProtectionInfo) => {
        // Obtain the youth mode status.
        const minorsProtectionMode: boolean = minorsProtectionInfo.minorsProtectionMode;
        // If your app frequently uses the device's youth mode status, cache the obtained status.
        hilog.info(0x0000, 'testTag',
          `Succeeded in getting minorsProtectionMode is: ${minorsProtectionMode}`);
        // The youth mode has been enabled. Obtain the age group information.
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

function dealGetMinorsInfoAllError(error: BusinessError<Object>): void {
  hilog.error(0x0000, 'testTag', `Failed to getMinorsProtectionInfo. Code: ${error.code}, message: ${error.message}`);
}
```

#### verifyMinorsProtectionCredential

verifyMinorsProtectionCredential(context: common.Context): Promise<boolean>

Verifies the password for the device's youth mode. When enabling the device's youth mode, parents are prompted to set a six-digit password as a credential to control the device's youth mode status. When a user needs to adjust the settings related to the youth mode of your app, you can call this API to launch the device's youth mode password verification screen, where a six-digit password is required. If the password is correct, **true** is returned. Otherwise, **false** is returned. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 5.0.0(12).

**System capability:** SystemCapability.AuthenticationServices.HuaweiID.MinorsProtection

**Since:** 5.0.0(12)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| context | [common.Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-common#context) | Yes | Context. The following contexts are supported for apps: [UIAbilityContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext) and [UIExtensionContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiextensioncontext). Apps cannot use [UIExtensionContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiextensioncontext) in non-full-screen components such as sheets, pop-ups, and sub-windows. The following context is supported for atomic services: [UIAbilityContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext). |

**Returns**

| Type | Description |
| --- | --- |
| Promise<boolean> | Promise used to return the result. The value **true** indicates that the password verification is successful, and **false** indicates that the password verification fails. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [ArkTS Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-account-kit).

| ID | Error Message |
| --- | --- |
| [401](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal#section401-parameter-check-failed) | Parameter error. Possible causes: 1. Mandatory parameters are left unspecified; 2. Incorrect parameter types. |
| [1001502009](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-account-kit#section1001502009-internal-error) | Internal error. |
| [1009900002](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-account-kit#section1009900002-youth-mode-not-enabled) | The minors mode is not enabled. |

**Example:**

```
import { minorsProtection } from '@kit.AccountKit';
import { hilog } from '@kit.PerformanceAnalysisKit';
import { BusinessError } from '@kit.BasicServicesKit';

try {
  // Check whether the device's youth mode is supported.
  if (minorsProtection.supportMinorsMode()) {
    // The following provides only code snippets. Use it in the custom component instance and pass a valid context object.
    minorsProtection.verifyMinorsProtectionCredential(this.getUIContext().getHostContext())
      .then((result: boolean) => {
        hilog.info(0x0000, 'testTag', `Succeeded in getting verify result is: ${result}`);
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

function dealVerifyAllError(error: BusinessError<Object>): void {
  hilog.error(0x0000, 'testTag', `Failed to verify. Code: ${error.code}, message: ${error.message}`);
}
```

#### leadToTurnOnMinorsMode

leadToTurnOnMinorsMode(context: common.Context): Promise<void>

Guides the user to enable the device's youth mode. You can call this API to launch the guide screen, where the user can choose to enable the device's youth mode or cancel the operation. If the user chooses to enable the youth mode, a promise object with no value is returned. Otherwise, an error code is returned. For details about the restrictions after the device's youth mode is enabled, please refer to [Basic Concepts](#basic-concepts). This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 5.0.0(12).

**System capability:** SystemCapability.AuthenticationServices.HuaweiID.MinorsProtection

**Since:** 5.0.0(12)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| context | [common.Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-common#context) | Yes | Context. The following contexts are supported for apps: [UIAbilityContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext) and [UIExtensionContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiextensioncontext). Apps cannot use [UIExtensionContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiextensioncontext) in non-full-screen components such as sheets, pop-ups, and sub-windows. The following context is supported for atomic services: [UIAbilityContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext). |

**Returns**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [ArkTS Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-account-kit).

| ID | Error Message |
| --- | --- |
| [401](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal#section401-parameter-check-failed) | Parameter error. Possible causes: 1. Mandatory parameters are left unspecified; 2. Incorrect parameter types. |
| [1001502009](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-account-kit#section1001502009-internal-error) | Internal error. |
| [1009900003](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-account-kit#section1009900003-operation-canceled-by-user) | The user canceled the operation. |
| [1009900005](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-account-kit#section1009900005-youth-mode-already-enabled) | The minors mode is already on. |
| [1009900007](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-account-kit#section1009900007-unsupported-account) | Unsupported HUAWEI ID. |
| [1009900011](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-account-kit#section1009900011-service-unavailable) | Service not available. |

**Example:**

```
import { minorsProtection } from '@kit.AccountKit';
import { hilog } from '@kit.PerformanceAnalysisKit';
import { BusinessError } from '@kit.BasicServicesKit';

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

function dealTurnOnAllError(error: BusinessError<Object>): void {
  hilog.error(0x0000, 'testTag', `Failed to leadToTurnOnMinorsMode. Code: ${error.code}, message: ${error.message}`);
}
```

#### leadToTurnOffMinorsMode

leadToTurnOffMinorsMode(context: common.Context): Promise<void>

Guides the user to disable the device's youth mode. You can call this API to launch the guide screen, where the user can choose to disable the device's youth mode. After the user disables the youth mode, the six-digit password set when the device's youth mode is enabled must be verified. If the verification is successful, a promise object with no value is returned. Otherwise, an error code is returned. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 5.0.0(12).

**System capability:** SystemCapability.AuthenticationServices.HuaweiID.MinorsProtection

**Since:** 5.0.0(12)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| context | [common.Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-common#context) | Yes | Context. The following contexts are supported for apps: [UIAbilityContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext) and [UIExtensionContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiextensioncontext). Apps cannot use [UIExtensionContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiextensioncontext) in non-full-screen components such as sheets, pop-ups, and sub-windows. The following context is supported for atomic services: [UIAbilityContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext). |

**Returns**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [ArkTS Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-account-kit).

| ID | Error Message |
| --- | --- |
| [401](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal#section401-parameter-check-failed) | Parameter error. Possible causes: 1. Mandatory parameters are left unspecified; 2. Incorrect parameter types. |
| [1001502009](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-account-kit#section1001502009-internal-error) | Internal error. |
| [1009900003](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-account-kit#section1009900003-operation-canceled-by-user) | The user canceled the operation. |
| [1009900006](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-account-kit#section1009900006-youth-mode-already-disabled) | The minors mode is already off. |
| [1009900011](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-account-kit#section1009900011-service-unavailable) | Service not available. |

**Example:**

```
import { minorsProtection } from '@kit.AccountKit';
import { hilog } from '@kit.PerformanceAnalysisKit';
import { BusinessError } from '@kit.BasicServicesKit';

try {
  // Check whether the device's youth mode is supported.
  if (minorsProtection.supportMinorsMode()) {
    // The following provides only code snippets. Use it in the custom component instance and pass a valid context object.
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

function dealTurnOffAllError(error: BusinessError<Object>): void {
  hilog.error(0x0000, 'testTag', `Failed to leadToTurnOffMinorsMode. Code: ${error.code}, message: ${error.message}`);
}
```

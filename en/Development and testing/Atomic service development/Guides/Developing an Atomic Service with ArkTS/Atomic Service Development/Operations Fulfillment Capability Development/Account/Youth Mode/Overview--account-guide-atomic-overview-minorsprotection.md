---
title: "Overview"
source: https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/account-guide-atomic-overview-minorsprotection
fileName: account-guide-atomic-overview-minorsprotection
lang: en
section: "Development and testing > Atomic service development > Guides > Developing an Atomic Service with ArkTS > Atomic Service Development > Operations Fulfillment Capability Development > Account > Youth Mode"
updated: "2026-11-19 02:50:25"
---
# Overview

The youth mode is designed to facilitate collaboration between your atomic service and the device to provide network protection for minors. By integrating Account Kit's [youth mode capabilities](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-minorsprotection), an atomic service can quickly and automatically switch their youth mode status by following the device's youth mode status, simplifying the setting process for parents and creating a safe and healthy online environment for minors.

#### Basic Concepts

- Minors
  Minors in this section refer to citizens under the age of 18 in the Chinese mainland.
- Restrictions after the device's youth mode is enabled
  1. Usage time limit: For minors aged 16 or above but under 18, the default daily usage duration is 2 hours. For those younger than 16, the default duration is 1 hour.
  2. Atomic service installation restrictions: By default, only age-appropriate atomic services are allowed to be installed.
  3. Atomic service opening restrictions: By default, only atomic services that have integrated the youth mode–related capabilities and have the minors_mode value configured as 1 are permitted to open. Parents can grant exemptions for specific atomic services to allow one-time use.
  4. Content access restrictions: An atomic service integrated with the device's youth mode will automatically enable it if the system-level youth mode is active. Once the youth mode is enabled, the atomic service will only display age-appropriate content.
  5. Restrictions on other system functions: Certain functions of the device will be limited. This includes things like uninstalling or updating atomic services, signing out of the HUAWEI ID, and using USB debugging. For a full rundown of these restrictions, go to Settings > Digital Balance.
- Age-appropriate atomic services
  An age-appropriate atomic service, as defined by HUAWEI AppGallery, is one whose age rating is equal to or lower than the age of an underage user. For example:
  1. An atomic service rated 12+ on HUAWEI AppGallery is considered suitable for a 13-year-old user, as they meet the age requirement.
  2. If an atomic service is rated 18+ on HUAWEI AppGallery, and a minor is only 7 years old, the atomic service is considered unsuitable for their age.
- Mobile guardian
  The **Mobile guardian** switch is provided under **Settings** > **HUAWEI ID** > **Family Sharing**. Once the **Mobile guardian** switch is turned on, the youth mode on the minor's device will be automatically disabled.
  Under mobile guardian, the age group information obtained from a minor's device (the device signed in with a HUAWEI ID of a user under 18 years old) corresponds to the age group of the HUAWEI ID currently signed in on the device. Moreover, as the minor's account age increases over time, the age group may change.

#### Youth Mode Capabilities

The capabilities of the on-device youth mode are listed as follows:

- [Obtaining the youth mode status and age group information](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-minorsprotection#getminorsprotectioninfosync): Your atomic service can obtain the device's youth mode status and enable or disable its own youth mode status accordingly. When enabling the device's youth mode, parents need to set the age information of the minor using the device. When the device's youth mode is enabled, your atomic service can obtain the age group of the minor currently set in the device's minor mode, and provide content and services suitable for that age group to the minor. Currently, the age groups are categorized as follows:
  - Under 3 years old
  - 3 years old or above but under 8 years old
  - 8 years old or above but under 12 years old
  - 12 years old or above but under 16 years old
  - 16 years old or above but under 18 years old
- [Enabling the device's youth mode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-minorsprotection#leadtoturnonminorsmode): You can call this API to launch a system-level guide that walks users through enabling the youth mode on their device.
- [Disabling the device's youth mode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-minorsprotection#leadtoturnoffminorsmode): You can call this API to launch a system-level guide that walks users through disabling the youth mode on their device.
- [Verifying the parent's identity](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-minorsprotection#verifyminorsprotectioncredential): To enable the device's minor mode, a parent sets a six-digit password. It acts as a key to control the youth mode status. Once the device's youth mode is enabled, you can call the API for verifying the parental identity as needed.

#### Scenarios

| Scenario | Description | Subscenario | How to Implement |
| --- | --- | --- | --- |
| [Following the Device's Youth Mode Status](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/account-system-atomic-minorsprotection) | The atomic service follows the device's youth mode status. | The atomic service obtains the device's youth mode status. | The atomic service obtains the device's youth mode status by [querying the status](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-minorsprotection#getminorsprotectioninfosync) or [subscribing to the youth mode enabling/disabling event](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/account-guide-atomic-notification-events#event-description). The atomic service's youth mode status must align with the device's. |
| [Enabling the Youth Mode Within the Atomic Service](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/account-atomic-turn-on-minorsprotection) | Users enable the device's youth mode within the atomic service. | A system-level guide is launched to walk users through enabling the device's youth mode. | The atomic service calls the [leadToTurnOnMinorsMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-minorsprotection#leadtoturnonminorsmode) API for enabling the device's youth mode. After the device's youth mode is enabled, the atomic service also turns its youth mode on accordingly. |
| [Disabling the Atomic Service's Youth Mode](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/account-atomicself-turn-off-minorsprotection) | The atomic service can disable the youth mode separately. | Users disable the youth mode of the atomic service. | The atomic service calls the [verifyMinorsProtectionCredential](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-minorsprotection#verifyminorsprotectioncredential) API for verifying the parent's identity. After the verification is successful, the youth mode of the atomic service is disabled. In addition, the flag indicating that the youth mode of the atomic service is disabled separately is set as **true**. |
| [Disabling the Atomic Service's Youth Mode (Query or Subscription Mode)](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/account-atomicself-turn-off-minorsprotection) | The atomic service can disable the youth mode separately. | The atomic service finds that the device's youth mode is enabled or disabled through a query or a common event subscription. | If the device's youth mode is enabled, but the flag indicating that the youth mode of the atomic service is disabled separately is set as **true**, the atomic service will not enable its youth mode. If the device's youth mode is enabled, and the flag is set as **false**, the atomic service will enable its youth mode. If the device's youth mode is disabled, the flag indicating that the youth mode of the atomic service is disabled separately will be set as **false** and the atomic service will disable its youth mode. |
| [Disabling the Device's Youth Mode](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/account-system-turn-off-atomic-minorsprotection) | Users disable the device's youth mode within the atomic service. | A system-level guide is launched to walk users through disabling the device's youth mode. | An atomic service calls the [leadToTurnOffMinorsMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-minorsprotection#leadtoturnoffminorsmode) API for guiding users to disable the device's youth mode. After the device's youth mode is disabled, the atomic service also turns its youth mode off accordingly. |
| [Adjusting Youth Mode Settings Within the Atomic Service](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/account-password-atomic-minorsprotection) | A parent adjusts the settings such as content preferences and usage time after successful identity verification. | The password verification screen is displayed to verify the parent's identity. | The atomic service calls the [verifyMinorsProtectionCredential](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-minorsprotection#verifyminorsprotectioncredential) API for verifying the parental control password. |

It is recommended that you configure the youth mode for an atomic service by referring to sections in [Following the Device's Youth Mode Status](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/account-system-atomic-minorsprotection), [Enabling the Youth Mode Within the Atomic Service](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/account-atomic-turn-on-minorsprotection), and [Disabling the Atomic Service's Youth Mode](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/account-atomicself-turn-off-minorsprotection).

For details about how to implement the youth mode, please refer to the [sample code project](https://gitcode.com/HarmonyOS_Samples/account-kit-samplecode-clientdemo-for-atomicservice-arkts) provided by Account Kit.

1. You can go to **Settings** > **Digital Balance** and tap **Enable Youth mode** to enable the youth mode.
2. In accordance with the **Law of the People's Republic of China on the Protection of Minors**, **Cybersecurity Law of the People's Republic of China**, **Personal Information Protection Law of the People's Republic of China**, **Regulation on the Protection of Minors in Cyberspace**, **Guidelines for the Development of Minor Mode on the Mobile Internet**, and other applicable laws and regulations, to strengthen the protection of minors online, we offer a youth mode (also known as minor mode) to create a safe and healthy digital environment for minors.
3. If your atomic service follows the youth mode on the device, **it is recommended that it use the name "Youth mode" that is the same as that on the device** for easier understanding.
4. If your atomic service, which follows the youth mode on the device, automatically synchronizes the youth mode status to other devices, there may be a situation where the youth mode cannot be turned off on other devices. This is a user experience issue that the atomic service needs to address.

#### Constraints

1. The youth mode is supported on phones, tablets, and PCs/2-in-1 devices. Starting from version 5.1.1(19), it is also supported on TVs.
2. Enabling or disabling the device's youth mode is unsupported in the following scenarios:
  1. The system version is earlier than HarmonyOS NEXT/5.0.x.
  2. The signed-in account is not registered in the Chinese mainland.
  3. The private space has been activated on a device.

For the preceding scenarios, you are advised to call the [canIUse](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/syscap#checking-whether-an-api-is-available) and [supportMinorsMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-minorsprotection#supportminorsmode) APIs to check whether the device environment supports the youth mode. A program crash error will occur if you call the youth mode–related APIs in an unsupported device environment.

1. If both the [canIUse](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/syscap#checking-whether-an-api-is-available) and [supportMinorsMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-minorsprotection#supportminorsmode) APIs return **true**, the device supports the youth mode–related system capability. The atomic service can associate itself with the youth mode–related system capability by implementing relevant functions described in this topic.
2. If the [canIUse](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/syscap#checking-whether-an-api-is-available) or [supportMinorsMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-minorsprotection#supportminorsmode) API returns **false**, the device does not support the youth mode–related system capability or relevant capability associations. In this case, the atomic service needs to build its own youth mode or cancel the entry to youth mode.

#### Integration Guidelines

When integrating the device's youth mode, follow the guidelines below:

1. After the device's youth mode is integrated, you need to declare that the youth mode is supported in your atomic service.
  - In the **module.json5** file of the **entry** module in the project, configure **meta-data** under the **module** property and set **minors_mode** to **1**, indicating that the atomic service supports the youth mode. If the **minors_mode** field is not configured or its value is not **1**, the youth mode is unsupported. When the device's youth mode is enabled, atomic services that do not support the youth mode will be defaulted to an inactive state.
    ```
    "module": {
      "name": "<name>",
      "type": "entry",
      "description": "<description>",
      "mainElement": "<mainElement>",
      "deviceTypes": [],
      "pages": "<pages>",
      "abilities": [],
      "metadata": [
        {
          "name": "minors_mode",
          "value": "1"
        }
      ],
      "extensionAbilities": []
    }
    ```
    1. If your atomic service declares that it supports the youth mode, it is recommended that your atomic service follows the device's youth mode status to provide age-appropriate content. For an atomic service whose youth mode does not follow the device's, the atomic service itself shall bear any related liabilities arising therefrom. You must ensure that the content provided by your atomic service in youth mode complies with all relevant laws, regulations, and regulatory requirements. You shall be solely responsible for any liabilities arising from any non-compliance.
    2. If you have modified your atomic service's usage control rules under **Digital Balance**, the latest modified rules shall prevail.
2. The atomic service needs to proactively synchronize the device's youth mode status, except for the scenario where users manually disable the youth mode of the atomic service.
3. After enabling the youth mode by following the device's youth mode status, your atomic service also obtains the age group information. Then, it needs to provide age-appropriate content and also block features that are inaccessible to the age group.
  Example: An atomic service detects that the device's youth mode is enabled through a query or a common-event subscription and the age group is 3 years old or older but younger than 8 years old, and it then automatically enables its youth mode. The atomic service will recommend age-appropriate content for this age group and block inappropriate features.

#### User Experience Design

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/70/v3/58LwnU2iTluwsEs8L8GreA/en-us_image_0000002787187410.png?HW-CC-KV=V1&HW-CC-Date=20261205T130653Z&HW-CC-Expire=31536000000&HW-CC-Sign=F371147B0FE9E2C402998346231CB48CA1862089AA7421646CE6AA88307F6C23)

When the youth mode is enabled, it is recommended that the atomic service's home screen follow the UX design suggested above to maintain a consistent user experience.

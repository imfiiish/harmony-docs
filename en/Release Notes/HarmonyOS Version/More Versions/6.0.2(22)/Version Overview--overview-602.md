---
title: "Version Overview"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/overview-602
fileName: overview-602
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.0.2(22)"
updated: "2026-09-14 03:12:06"
---
# Version Overview

Building upon HarmonyOS 6.0.1(21), HarmonyOS 6.0.2(22) further enhances the development capabilities. ArkUI enhances the capabilities of scrollable components and supports more configurable and custom attributes. Ability Kit enhances the capability of UIAbilityContext to manage the application's own UIAbility. ArkWeb strengthens end-user interaction capabilities, elevating the interactive experience of webpages. The Bluetooth module of Connectivity Kit enhances the capability to obtain socket link information. The UITest module of Test Kit enhances simulated interaction capabilities. The FAST Kit is introduced to provide high-performance algorithms and accelerated data structure services. For details, see [New and Enhanced Features](https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/os-new-feature-602) of the OS platform.

DevEco Studio further enhances its AI-powered smart programming and Code Linter static analysis capabilities. Compilation and build scripts (such as **hvigorfile.ts**) now support code completion, navigation, and other editing features. Additionally, visual debugging capabilities for databases are newly supported, among other improvements. For more details, see [New and Enhanced Features](https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/deveco-studio-new-features-602) of DevEco Studio.

#### Version Information

Correct version mappings allow for a smoother experience in application development.

Before reading the version updates and changes, ensure that the version mapping is consistent with the developer suite you are using.

#### 6.0.2(22) Developer Suite

| **Software Package** | **Release Type** | **Version** | **Released On** |
| --- | --- | --- | --- |
| API version | Release | 6.0.2(22) *Note**: The range of API capabilities supported by the device system is determined by its **API version**.* | 2026-01-21 |
| DevEco Studio | Release | DevEco Studio 6.0.2 Release (6.0.2.670) (Patch release) | 2026/08/31 |
| DevEco Studio 6.0.2 Release (6.0.2.660) (Patch release) | 2026-05-12 |  |  |
| DevEco Studio 6.0.2 Release (6.0.2.650) (Patch release) | 2026-03-30 |  |  |
| DevEco Studio 6.0.2 Release (6.0.2.642) (Patch release) | 2026-03-06 |  |  |
| DevEco Studio 6.0.2 Release (6.0.2.640) | 2026-01-21 |  |  |
| SDK | Release | HarmonyOS 6.0.2 Release SDK Based on OpenHarmony SDK Ohos_sdk_public 6.0.2.130 (API 22 Release) | 2026-01-21 |

- To query the API version, tap the device name in Settings of the device and go to About.

- To query the DevEco Studio version, choose **Help** > **About DevEco Studio** on DevEco Studio. To download the latest DevEco Studio version, click here.
- The SDK is integrated into DevEco Studio, and the matching version is automatically installed when you install DevEco Studio. To query the SDK version, choose **Help** > **About HarmonyOS SDK** on DevEco Studio.

#### Application Project Version Configuration Recommendations

To ensure [compatibility across devices with different system versions](https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/app-compatibility), you must correctly configure the SDK version dependencies for your application project.

For applications developed with this version, the following configurations are recommended in the **build-profile.json5** file.

| **Configuration Item in build-profile.json5** | **Existing Application** | **New Application** |  |
| --- | --- | --- | --- |
| **Recommended Configuration** | **Configuration Example** |  |  |
| compileSdkVersion | No explicit configuration is needed. By default, the matched SDK version is used during compilation, which is as follows: "compileSdkVersion": "6.0.2(22)" | N/A | The [6.0.0(20)](https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/overview-600) version is recommended for development. |
| compatibleSdkVersion | Whenever possible, maintain consistency with the **compatibleSdkVersion** used before project upgrade. | Same as that before the upgrade, for example: "compatibleSdkVersion": "5.0.5(17)" |  |
| targetSdkVersion | Option 1 (recommended): Adapt to the latest changes and use **"targetSdkVersion": "6.0.2(22)"**. Option 2: If adaptation is deferred, retain the pre-upgrade value. | 1. Example for option 1: "targetSdkVersion": "6.0.2(22)" 2. Example for option 2: "targetSdkVersion": "5.0.5(17)" |  |

#### Historical Beta Versions

#### 6.0.2(22) Beta1

| **Software Package** | **Release Type** | **Version** | **Released On** |
| --- | --- | --- | --- |
| API Version | Beta | 6.0.2(22) Beta1 *Note**: The range of API capabilities supported by the device system is determined by its **API version**.* | 2026-01-04 |
| DevEco Studio | Beta | DevEco Studio 6.0.2 Beta1 (6.0.2.636) | 2026-01-04 |
| SDK | Beta | HarmonyOS 6.0.2 Beta1 SDK Based on OpenHarmony SDK Ohos_sdk_public 6.0.2.129 (API 22 Beta1) | 2026-01-04 |

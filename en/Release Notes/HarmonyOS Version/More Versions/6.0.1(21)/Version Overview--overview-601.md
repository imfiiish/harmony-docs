---
title: "Version Overview"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/overview-601
fileName: overview-601
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.0.1(21)"
updated: "2026-09-14 03:12:07"
---
# Version Overview

Based on version 6.0.0(20), 6.0.1(21) further enhances ArkUI component capabilities, adding a set of C APIs for attribute styles and improving the SVG parsing capability of the **Image** component. Ability Kit is enhanced with improved result handling for application launches; for ArkWeb, the **WebView** component's capabilities are strengthened; Background Tasks Kit gains support for parallel creation of multiple similar continuous tasks; Map Kit is expanded with more directly callable scenarios. For details, see [New and Enhanced Features](https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/os-new-feature-601) of the OS platform.

DevEco Studio further enhances AI-assisted programming and Code Linter static detection capabilities. Project-level configuration files introduce several optional configuration fields. For more details, see [New and Enhanced Features](https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/deveco-studio-new-features-601) of DevEco Studio.

#### Version Information

Correct version mappings allow for a smoother experience in application development.

Before reading the version updates and changes, ensure that the version mapping is consistent with the developer suite you are using.

#### 6.0.1(21) Developer Suite

| **Software Package** | **Release Type** | **Version** | **Released On** |
| --- | --- | --- | --- |
| API version | Release | 6.0.1(21) *Note**: The range of API capabilities supported by the device system is determined by its **API version**.* | 2025-11-20 |
| DevEco Studio | Release | DevEco Studio 6.0.1 Release (6.0.1.268) (Patch release) | 2026-02-13 |
| DevEco Studio 6.0.1 Release (6.0.1.260) (Patch release) | 2025-12-17 |  |  |
| DevEco Studio 6.0.1 Release (6.0.1.251) (Patch release) | 2025-11-24 |  |  |
| DevEco Studio 6.0.1 Release (6.0.1.249) | 2025-11-20 |  |  |
| SDK | Release | HarmonyOS 6.0.1 Release SDK Based on OpenHarmony SDK Ohos_sdk_public 6.0.1.112 (API 21 Release) | 2025-11-20 |

- To query the API version, tap the device name in Settings of the device to go to About.

- To query the DevEco Studio version, choose **Help** > **About DevEco Studio** on DevEco Studio. To download the latest DevEco Studio version, click here.
- The SDK is integrated into DevEco Studio, and the matching version is automatically installed when you install DevEco Studio. To query the SDK version, choose **Help** > **About HarmonyOS SDK** on DevEco Studio.

#### Application Project Version Configuration Recommendations

To ensure [compatibility across devices with different system versions](https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/app-compatibility), you must correctly configure the SDK version dependencies for your application project.

For applications developed with this version, the following configurations are recommended in the **build-profile.json5** file.

| **Configuration Item in build-profile.json5** | **Existing Application** | **New Application** |  |
| --- | --- | --- | --- |
| **Recommended Configuration** | **Configuration Example** |  |  |
| compileSdkVersion | No explicit configuration is needed. By default, the matched SDK version is used during compilation, which is as follows: "compileSdkVersion": "6.0.1(21)" | N/A | The [6.0.0(20)](https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/overview-600) version is recommended for development. |
| compatibleSdkVersion | Whenever possible, maintain consistency with the **compatibleSdkVersion** used before project upgrade. | Same as that before the upgrade, for example: "compatibleSdkVersion": "5.0.5(17)" |  |
| targetSdkVersion | Option 1 (recommended): Adapt to the latest changes and use **"targetSdkVersion": "6.0.1(21)"**. Option 2: If adaptation is deferred, retain the pre-upgrade value. | 1. Example for option 1: "targetSdkVersion": "6.0.1(21)" 2. Example for option 2: "targetSdkVersion": "5.0.5(17)" |  |

#### Historical Beta Versions

#### 6.0.1(21) Beta1

| **Software Package** | **Release Type** | **Version** | **Released On** |
| --- | --- | --- | --- |
| API version | Beta | 6.0.1(21) Beta1 *Note**: The range of API capabilities supported by the device system is determined by its **API version**.* | 2025-11-06 |
| DevEco Studio | Beta | DevEco Studio 6.0.1 Beta1 (6.0.1.246) | 2025-11-06 |
| SDK | Beta | HarmonyOS 6.0.1 Beta1 SDK Based on OpenHarmony SDK Ohos_sdk_public 6.0.1.111 (API 21 Beta1) | 2025-11-06 |

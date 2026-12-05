---
title: "Version Overview"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/overview-600
fileName: overview-600
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.0.0(20)"
updated: "2026-09-14 03:12:07"
---
# Version Overview

The developer version of HarmonyOS 6.0.0(20) was officially released on September 25, 2025.

Based on HarmonyOS 5.1.1(19), HarmonyOS 6.0.0(20) enhances ArkUI component features by adding multiple system components and optimizing component calling details. The Chromium kernel of ArkWeb has been upgraded to version 132 to enhance ArkWeb capabilities. The device-side intelligent Q&A model is now available. The intelligent data retrieval C APIs are added to support vectorization, knowledge retrieval, and knowledge Q&A. MvtOverlay, FlowFieldOverlay, MassPointOverlay, and heat map overlay are added to enhance map capabilities. Marker icons can be generated using custom components. For details, see [New and Enhanced Features of the OS](https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/os-new-feature-600).

DevEco Studio adds AI-assisted programming to further improve the compilation and build efficiency and optimize memory usage. ArkUI Inspector allows expanding applications in 3D by component, making it easier to view the nesting and occlusion relationships between components. Intelligent profiling is enhanced to analyze memory allocation issues and heap memory snapshot issues. For details, see [New and Enhanced Features of DevEco Studio](https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/deveco-studio-new-features-600).

#### Version Information

Correct version mappings allow for a smoother experience in application development.

Before reading the version updates and changes, ensure that the version mapping is consistent with the developer suite you are using.

#### 6.0.0(20) Release Developer Suite

| **Software Package** | **Release Type** | **Version** | **Released On** |
| --- | --- | --- | --- |
| API version | Release | 6.0.0(20) *Note**: The range of API capabilities supported by the device system is determined by its **API version**.* | 2025-09-25 |
| DevEco Studio | Release | DevEco Studio 6.0.0 Release (6.0.0.878) (Patch release) | 2025/12/24 |
| DevEco Studio 6.0.0 Release (6.0.0.868) (Patch release) | 2025/10/23 |  |  |
| DevEco Studio 6.0.0 Release (6.0.0.858) | 2025-09-25 |  |  |
| SDK | Release | HarmonyOS 6.0.0 Release SDK Based on OpenHarmony SDK Ohos_sdk_public 6.0.0.47 (API 20 Release) | 2025-09-25 |

- To query the API version, tap the device name in Settings of the device and go to About.

- To query the DevEco Studio version, choose **Help** > **About DevEco Studio** on DevEco Studio. To download the latest DevEco Studio version, click here.
- The SDK is integrated into DevEco Studio, and the matching version is automatically installed when you install DevEco Studio. To query the SDK version, choose **Help** > **About HarmonyOS SDK** on DevEco Studio.

#### Application Project Version Configuration Recommendations

To ensure [compatibility across devices with different system versions](https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/app-compatibility), you must correctly configure the SDK version dependencies for your application project.

For applications developed with this version, the following configurations are recommended in the **build-profile.json5** file.

| **Configuration Item in build-profile.json5** | **Existing Application** | **New Application** |  |
| --- | --- | --- | --- |
| **Recommended Configuration** | **Configuration Example** |  |  |
| compileSdkVersion | No explicit configuration is needed. By default, the matched SDK version is used during compilation, which is as follows: "compileSdkVersion": "6.0.0(20)" | N/A | The [6.0.0(20)](https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/overview-600) version is recommended for development. |
| compatibleSdkVersion | Whenever possible, maintain consistency with the **compatibleSdkVersion** used before project upgrade. | Same as that before the upgrade, for example: "compatibleSdkVersion": "5.0.5(17)" |  |
| targetSdkVersion | Option 1 (recommended): Adapt to the latest changes and use **"targetSdkVersion": "6.0.0(20)"**. Option 2: If adaptation is deferred, retain the pre-upgrade value. | 1. Example for option 1: "targetSdkVersion": "6.0.0(20)" 2. Example for option 2: "targetSdkVersion": "5.0.5(17)" |  |

#### Historical Beta Versions

#### 6.0.0(20) Beta5

| **Software Package** | **Release Type** | **Version** | **Released On** |
| --- | --- | --- | --- |
| API version | Beta | 6.0.0(20) Beta5 *Note**: The range of API capabilities supported by the device system is determined by its **API version**.* | 2025-09-15 |
| DevEco Studio | Beta | DevEco Studio 6.0.0 Beta5 (6.0.0.848) | 2025-09-15 |
| SDK | Beta | HarmonyOS 6.0.0 Beta5 SDK Based on OpenHarmony SDK Ohos_sdk_public 6.0.0.47 (API 20 Beta5) | 2025-09-15 |

#### 6.0.0(20) Beta3

| **Software Package** | **Release Type** | **Version** | **Released On** |
| --- | --- | --- | --- |
| API version | Beta | 6.0.0(20) Beta3 *Note**: The range of API capabilities supported by the device system is determined by its **API version**.* | 2025-08-20 |
| DevEco Studio | Beta | DevEco Studio 6.0.0 Beta3 (6.0.0.828) | 2025-08-20 |
| SDK | Beta | HarmonyOS 6.0.0 Beta3 SDK Based on OpenHarmony SDK Ohos_sdk_public 6.0.0.45 (API 20 Beta3) | 2025-08-20 |

#### 6.0.0(20) Beta2

| **Software Package** | **Release Type** | **Version** | **Released On** |
| --- | --- | --- | --- |
| API version | Beta | 6.0.0(20) Beta2 *Note**: The range of API capabilities supported by the device system is determined by its **API version**.* | 2025-07-23 |
| DevEco Studio | Beta | DevEco Studio 6.0.0 Beta2 (6.0.0.456) | 2025-07-23 |
| SDK | Beta | HarmonyOS 6.0.0 Beta2 SDK Based on OpenHarmony SDK Ohos_sdk_public 6.0.0.39 (API 20 Beta2) | 2025-07-23 |

#### 6.0.0(20) Beta1

| **Software Package** | **Release Type** | **Version** | **Released On** |
| --- | --- | --- | --- |
| API version | Beta | 6.0.0(20) Beta1 *Note**: The range of API capabilities supported by the device system is determined by its **API version**.* | 2025-06-20 |
| DevEco Studio | Beta | DevEco Studio 6.0.0 Beta1 (6.0.0.418SP) | 2025-06-25 |
| DevEco Studio 6.0.0 Beta1 (6.0.0.418) | 2025-06-20 |  |  |
| SDK | Beta | HarmonyOS 6.0.0 Beta1 SDK Based on OpenHarmony SDK Ohos_sdk_public 6.0.0.35 (API 20 Beta1) | 2025-06-20 |

---
title: "Development Overview"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/store-attribution-introduction
fileName: store-attribution-introduction
lang: en
section: "Guides and API references > Guides > Application Services > AppGallery Kit > App Attribution Service"
updated: "2026-12-02 11:48:27"
---
# Development Overview

The app attribution service is a device-side attribution capability provided by Huawei. It operates independently of user identifiers.

After a user installs an app or generates in-app conversions, this service analyzes the user's pre-conversion behavioral data to identify the user's source and the reasons for conversions. It then posts back the attribution result to the distribution platform, developer, and attribution monitoring platform. Developers can use the attribution result to analyze the effectiveness of ad delivery, assess the quality of channels, and optimize ad strategies. Similarly, distribution platforms can use this information to evaluate the commercial value of channels and enhance marketing performance.

#### Service Process

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/44/v3/NYWM6Xg8Q0qE0PDPuDRmZA/en-us_image_0000002828550189.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130455Z&HW-CC-Expire=31536000000&HW-CC-Sign=73B8563F8EAB7CF5173EA2879D23BB360F90C47A7D2BA8730D5A5AF4A32C76BB)

The following table describes tasks in the service process.

| No. | Task | Description |
| --- | --- | --- |
| 1 | [Register an attribution role](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/store-attribution-register#registering-an-attribution-role) | An app ecosystem partner registers an attribution role and configures necessary information on the cloud platform of the app attribution service, including the name, postback URL (URL for receiving the attribution result), and public key. After a successful registration, the platform generates an attribution role ID. App ecosystem partners comprise developers, distribution platforms, and attribution monitoring platforms. |
| 2 | [Register an attribution source](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/store-attribution-developmentguide#registering-attribution-sources) | A media app or distribution platform calls [registerSource](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-attributionmanager#attributionmanagerregistersource) to register an attribution source (impression or click). |
| 3 | [Register a conversion event](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/store-attribution-developmentguide#registering-conversion-events) | A developer's app or an attribution monitoring platform calls [registerTrigger](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-attributionmanager#attributionmanagerregistertrigger) to register a conversion event. |
| 4 | [Post back the attribution result](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/store-attribution-receive) | The app attribution service posts the attribution result back to the app ecosystem partner through the postback URL. |
| 5 | [Perform debugging](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/store-attribution-test) | The app attribution service provides the debugging function. Call the debugging API to ensure a smooth interworking process and verify the basic capabilities including attribution postback. |

#### Constraints

- Relevant apps must have been released on AppGallery.
- All developers who access the app attribution service must strictly adhere to laws, regulations, terms of signed agreements, and requirements outlined in developer documentation when handling users' personal information.
- It is prohibited to report or transparently transmit personal information through the app attribution service.
- The debugging API of the app attribution service currently supports the Emulator running on Arm and x86 architectures.
- The app attribution service supports phones and tablets. Starting from 6.1.0(23), it also supports PCs/2-in-1 devices and TVs.

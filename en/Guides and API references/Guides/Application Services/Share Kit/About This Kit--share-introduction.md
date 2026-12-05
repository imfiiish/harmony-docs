---
title: "About This Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/share-introduction
fileName: share-introduction
lang: en
section: "Guides and API references > Guides > Application Services > Share Kit"
updated: "2026-12-02 11:48:11"
---
# About This Kit

Share Kit provides cross-app and cross-device sharing of text, images, and videos.

To share content to another app or device through Share Kit, an app needs to send configuration about the content to be shared and its preview style to Share Kit. Share Kit then processes the sharing request based on the scenario:

- If the content is to be shared to another app, Share Kit constructs a sharing panel based on the shared data type and quantity of shared items to provide users with content preview, recommended sharing contacts, associated apps, and relevant operations. Users can quickly select the target app to share content or choose the desired operation.
- If the content is to be shared to another device, Share Kit constructs a preview page based on the shared data type and quantity of shared items for cross-device sharing.

To receive the shared content, the target app needs to be displayed on the sharing panel. You need to develop the data processing ability and declare it in the target app's configuration file based on the configuration requirements. Social apps can provide contact information through the API of [Intents Kit](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/intents-introduction) so that a user can share content to a specified contact.

The [Sample Code](https://gitcode.com/harmonyos_samples/share-kit_-sample-code_-clientdemo_-arkts) provided by Share Kit showcases the integration mode, examples of text/image sharing, example of Tap to Transfer, and widget templates. You can refer to the sample code to develop your app.

**Figure 1** Sharing panel on a phone

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/54/v3/3Y1QZGLMQJmyijilkWh3aA/en-us_image_0000002828550543.png?HW-CC-KV=V1&HW-CC-Date=20261205T130506Z&HW-CC-Expire=31536000000&HW-CC-Sign=56FE33C6DFC87297B6CD6DD29F9073ABCCF18A6506F66AD2422433B16AB25438)

**Figure 2** Tap to Transfer through Huawei Share across phones

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0b/v3/mKJZ93-MSgGdVW9uVEZXIQ/en-us_image_0000002828670475.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130506Z&HW-CC-Expire=31536000000&HW-CC-Sign=25A5480979299373F6B81F4DE428C9F848104B219A7FC9E36E6F2DF9829842E7)

**Figure 3** Tap to Transfer between a phone and a PC/2-in-1 device

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cf/v3/iE_Wm45zRLShSAPqgA9WhA/en-us_image_0000002800270588.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130506Z&HW-CC-Expire=31536000000&HW-CC-Sign=6D020656A33E9E5543E02A14C1F12757CA458AE70709BE895ADD82CDB3CFDB89)

#### Basic Concepts

- Host app
  App that initiates the sharing. The host app calls the sharing API to configure information such as the content to be shared and preview style and displays the sharing panel.
- Target app
  App that receives the shared content. You need to develop the data processing ability in the target app and declare the ability according to the target app integration guide, so that the package management service can identify the ability supported by the app.
- Content area
  Displays the title, preview, and selection of the shared content.
- Recommendation area
  Integrates Share Kit and [Intents Kit](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/intents-introduction) and uses algorithms to efficiently and accurately recommend devices and target app users that can process the shared content.
- Sharing mode area
  Obtains target apps that support the shared content through the package management service of HarmonyOS. The following redirection methods are supported:
  1. Redirects to the **UIAbility** component in the target app.
  2. Redirects to the **ExtensionAbility** component provided by the target app (hereinafter referred to as the sharing details page).
  The target app developer needs to configure the description of the **UIAbility** and **ExtensionAbility** components in the [module.json5 configuration file](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/module-configuration-file) to declare the supported types of shared data.
- Operation area
  Provides content-related operations, such as copying, saving, saving as, and printing.

#### Mechanism

**Figure 4** Mechanism of content sharing

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/07/v3/l96b5ZVFQUi1zKkyYQPfAA/en-us_image_0000002800110652.png?HW-CC-KV=V1&HW-CC-Date=20261205T130506Z&HW-CC-Expire=31536000000&HW-CC-Sign=5E6A40AC683948130F05C0A4A0AA3A057EB889F578122E8D4BA67A8FF201E3E4)

| App Type | Logic |
| --- | --- |
| Host app | You need to provide a sharing entry for the content to be shared in the host app. When a user taps **Share**, the host app needs to send configuration about the shared content to Share Kit and starts the sharing panel. - [Initiating Content Sharing Through the Sharing Panel](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/share-mobilephone-app-share) - [Tap to Transfer](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/knock-share-between-phones-overview) |
| Target app | 1. You need to develop a data processing component in the target app. The following sharing methods are available: - [Processing the Shared Content Inside a Target App](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/share-interface-description) - [Processing the Shared Content on the Sharing Details Page](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/share-sec-panel) 2. (Optional) Social apps can provide contact information in recent sharings to [Intents Kit](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/intents-introduction) based on the [Intents Kit](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/intents-introduction) integration specifications. Share Kit obtains recommendation information from [Intents Kit](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/intents-introduction). When a user selects a recommended contact, Share Kit sends the contact information to the target app together with the shared content. The target app then directly sends the content to the specified user based on the contact information. |

#### Constraints

- Devices
  | Capability | Phone | Tablet | PC/2-in-1 Device | TV |
  | --- | --- | --- | --- | --- |
  | System Share | Supported | Supported | Supported | Partially supported (Only sharing to nearby devices is supported. System operations and sharing to other apps are not supported.) |
  | Tap to Transfer | Supported | Supported | Supported | Not supported |
  | Grab & drop | Supported | Supported | Supported | Not supported |
- Usage
  - The data types defined by the host app and target app must comply with the Uniform Type Descriptor (UTD) specifications provided by the Unified Data Management Framework (UDMF). The supported content types must be configured in the target app configuration file. If all image types are supported, declare general.image.
  - The total size of the description about shared data configured in the host app cannot exceed 200 KB, and the total number of shared items cannot exceed 500.

#### Emulator Support

This kit is supported on the Emulator.

There are some general differences between the Emulator and real devices. For details, please refer to [Differences Between the Emulator and the Real Device](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-emulator-specification).

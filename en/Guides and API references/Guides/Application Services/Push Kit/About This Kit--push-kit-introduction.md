---
title: "About This Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/push-kit-introduction
fileName: push-kit-introduction
lang: en
section: "Guides and API references > Guides > Application Services > Push Kit"
updated: "2026-12-02 11:48:10"
---
# About This Kit

Push Kit is a messaging service provided for you to establish a cloud-to-device messaging channel. With Push Kit integrated, any HarmonyOS app can send real-time, eye-catching messages to the right users at the right time, boosting user awareness and engagement.

#### Quick Start

For details about how to integrate Push Kit, please refer to [Getting Started](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/push-gettingstart).

#### Highlights

- **Stable and reliable messaging channel**
  Push Kit offers a system-level persistent connection that can be used to push messages in real time, even when your app is not running.
- **Rich message styles**
  Push Kit offers a variety of message display options, including text styles, large message icons, multi-line text, and badges, to cater to your diverse and personalized messaging needs.
- **Flexible scenario-specific messages**
  You can leverage scenario-specific messages to reach users flexibly in a wide range of scenarios. For example, your app can leverage in-app call messages for making voice and video calls, utilize text-to-speech messages for service implementation of voice broadcasting, and employ background messages to update app configurations.

#### Notification Scenarios of Push Messages

Push messages are notifications sent from an app to Huawei devices via **Push Kit**. Users will receive notifications through the notification panel, banners, lock screen, app icon badges, and notification icons.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/10/v3/ALA2CckfSjmlL_Dbb6S3ig/en-us_image_0000002828550473.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130504Z&HW-CC-Expire=31536000000&HW-CC-Sign=B7712F7EA74F7CF67D2B529B5A37BFAA668CDCD0CB4BDC6E211706BFA8A2A49F)

For details about each scenario, please refer to [Notification Scenarios](https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/system-features-notification-0000001793074217#section162699204401).

#### Message Types

Push Kit supports the following message types.

| Message Type | Description |
| --- | --- |
| [Notification message](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/push-send-alert) | A notification message is directly sent by Push Kit and displayed in the notification panel, on the lock screen, or as a banner. Users can tap the message to launch the corresponding app. You can [configure the notification message layout](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/push-send-alert#configuring-the-notification-message-layout) to attract users. Common use scenarios: travel reminder and account status |
| [Text-to-speech message](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/push-send-extend-noti) | When a user device receives a text-to-speech message from your app, Push Kit will start a subprocess of your app to handle the relevant service logic. Common use scenarios: voice broadcast |
| [Widget update message](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/push-form-update) | Your app can push updated widget content via widget update messages at appropriate times to boost user awareness and engagement. Common use scenarios: ride hailing and package delivery tracking |
| [Background message](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/push-background) | Upon receiving a background message, the device will transfer the message to the app if the app is currently running in the foreground. Otherwise, the message will be cached for later delivery after the app is launched. Common use scenarios: notifications of app configuration updates |
| [Live view message](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/push-update-liveview) | Your app can request the Push Kit server to create or update a live view. Common use scenarios: live score and ride hailing status updates |
| [In-app call message](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/push-voip) | This type of messages empowers your app with voice and video call capabilities. Common use scenarios: voice/video call |
| [Badge update message](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/push-send-badge) | A badge update message is used to set the badge number for an app to remind users to check for message updates. Common use scenarios: multi-device badge synchronization for instant messaging apps |
| [MDM message](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/push-mdm) | MDM messages apply to device management scenarios to deliver management instructions to devices. MDM apps can still receive MDM messages when running in the background. Common use scenarios: enterprise IT departments delivering remote operation instructions |

#### Service Process

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e0/v3/-uNIeTw0TQWoMtfGsbYI8Q/en-us_image_0000002828670405.png?HW-CC-KV=V1&HW-CC-Date=20261205T130504Z&HW-CC-Expire=31536000000&HW-CC-Sign=7BF28FC215EFC1AAF7F3E9FA2ADB96A42E19FAB4723516DA963240D57870D17A)

The service process of Push Kit is as follows:

1. An app calls Push Kit to obtain a push token.
2. The app reports information including the obtained push token to the app server.
3. The app server sends a push message request to the Push Kit server. The notification function of the app is disabled by default. Before requesting message push, request user authorization for sending notifications. For details, please refer to [Requesting Notification Authorization](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/notification-enable).
4. The Push Kit server delivers the message to Push Kit.
5. Push Kit processes the message.

#### Constraints

#### Factors Affecting the Delivery Rate

Push Kit functions as a secure and reliable system-level messaging channel to ensure successful message delivery. The message delivery rate may be affected by the following factors:

- Whether the target device is connected to the network. Push Kit caches a message if the target device is offline, and delivers the message after the device goes online.
- Whether the app has been uninstalled from the target device.
- Whether the network status of the target device is stable.
- Security control policies of the target device.

#### Message Timeliness

When the device network is in good conditions and not congested, Push Kit utilizes intelligent push policies to reduce the messaging latency.

To reduce disturbance to a user, the OS will learn their behavioral habits, predict their sleep time, and implement message delivery control during their sleep. Push Kit caches messages pushed during this period (excluding in-app call messages or VoIP messages with **category** set to **VoIP**). Push Kit will redeliver the messages to the user device until the user wakes up.

#### Message Length and Quantity Limits

- The message body cannot exceed 4096 bytes (excluding the token). Otherwise, error code [80300008](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/push-scenariozed-api-response#section80300008-message-body-size-exceeds-4096-bytes-excluding-push-tokens) will be returned.
- For each project, a maximum of 1000 test messages can be pushed altogether per day. Formal messages have different quotas depending on the specific scenarios. For details, please refer to [Message Frequency Control](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/push-msg-freq-control).

#### Network Constraints

If the network a device is connected to is protected by a firewall or subject to network access restrictions, ensure that traffic is allowed on the ports listed below, so that your message delivery rate will not be affected.

Port numbers:

- 5223
- 443

The Push Kit server's IP address that devices connect to is dynamically assigned, making it impossible to allow traffic access by configuring an IP trustlist. You are advised to use a device on an unrestricted network or allow traffic on the ports listed above.

#### Supported Countries/Regions

For details about the countries/regions where wearables are supported, please refer to [Supported Countries/Regions](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/push-country). Other devices listed in [Supported Devices](#supported-devices) are supported only in the Chinese mainland.

#### Supported Devices

Push Kit supports phones, tablets, PCs/2-in-1 devices, wearables, TVs, and cars.

Wearables are supported only when they are used independently with Internet access. They are not supported when they are connected to phones.

#### Cloud-hosted Real Device Description

Push Kit does not support debugging on cloud-hosted real devices.

#### Emulator Support

Push Kit supports the Emulator, but there are some differences in feature support between real devices and the Emulator:

- General differences: For details, please refer to Differences Between the Emulator and the Real Device.
- The Emulator does not support the push of text-to-speech messages, live view messages, or in-app call messages.

#### Relationship with Other Kits

- Push Kit establishes a messaging channel from the cloud side to devices, enabling real-time message delivery from the cloud side. If you want to push notifications directly from devices, leverage capabilities of [Notification Kit](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/notification-overview).
- To [push a widget update message](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/push-form-update), use [Form Kit](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/formkit-overview) to create a widget for your app first.
- To [push a live view update message](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/push-update-liveview), use [Live View Kit](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/liveview-introduction) to create a local live view first.
- To [push an in-app call message](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/push-voip), use [Call Service Kit](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/call-introduction) to manage app calls.

#### Sample Code

Refer to the [sample code](https://gitcode.com/harmonyos_samples/push-kit-sample-code-clientdemo-arkts) of Push Kit.

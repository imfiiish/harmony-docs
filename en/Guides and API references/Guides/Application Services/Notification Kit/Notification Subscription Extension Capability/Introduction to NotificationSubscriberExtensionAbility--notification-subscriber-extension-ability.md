---
title: "Introduction to NotificationSubscriberExtensionAbility"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/notification-subscriber-extension-ability
fileName: notification-subscriber-extension-ability
lang: en
section: "Guides and API references > Guides > Application Services > Notification Kit > Notification Subscription Extension Capability"
updated: "2026-12-02 11:48:34"
---
# Introduction to NotificationSubscriberExtensionAbility

#### Functionality Overview

The core purpose of this extension ability is to allow third-party apps to receive system notifications. In this extension ability, an app can implement data transmission with a wearable. After the app sends a notification to the [distributed notification](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/notification-glossary#distributed-notification) service, the service forwards the notification to the [NotificationSubscriberExtensionAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-notificationsubscriberextensionability) implemented by the third-party app. If no new notification is published within a certain period of time, the currently running [NotificationSubscriberExtensionAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-notificationsubscriberextensionability) is automatically destroyed by the system.

#### Prerequisites

- The user has paired the wearable with the phone using the wearable app.
- In the wearable app, the user has enabled the Allow obtaining local notifications and Obtained local notifications switches in the semi-modal dialog box launched by the openSubscriptionSettingsWithResult API.
- For devices that support HFP connection, ensure that the HFP connection remains active at all times.

#### When to Use

- Use scenario: Synchronize system notifications to a wearable.
- Transmission modes: Bluetooth Low Energy (BLE) and classic Bluetooth.

#### Constraints

1. This sample runs only on standard systems and supports phones and tablets.
2. This sample uses the stage model and requires an SDK with API version 22 or later.
3. This sample can only be compiled and run in DevEco Studio 6.0.2 or later.
4. The third-party wearable application should request the ohos.permission.SUBSCRIBE_NOTIFICATION permission (system_basic level).

#### Working Principles

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/76/v3/oLqY2ZQ4QVq33fpSNcL0aQ/en-us_image_0000002800270476.png?HW-CC-KV=V1&HW-CC-Date=20261205T130502Z&HW-CC-Expire=31536000000&HW-CC-Sign=C5940FBA2443AE65BA63BDF53AF3FEAA68A65E219D27D60833870313F797D08D)

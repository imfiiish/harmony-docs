---
title: "NotificationExtensionSubscriptionInfo"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-notificationextensionsubscriptioninfo
fileName: js-apis-inner-notificationextensionsubscriptioninfo
lang: en
section: "Guides and API references > API references > Application Services > Notification Kit > ArkTS APIs > Notification"
updated: "2026-12-02 11:55:16"
---
# NotificationExtensionSubscriptionInfo

The **NotificationExtensionSubscriptionInfo** module describes the information about notification extension subscription.

The initial APIs of this module are supported since API version 22. Newly added APIs will be marked with a superscript to indicate their earliest API version.

#### NotificationExtensionSubscriptionInfo

**System capability**: SystemCapability.Notification.Notification

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| type | [notificationExtensionSubscription.SubscribeType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-notificationextensionsubscription#subscribetype) | No | No | Subscription type, specifying the subscription method for notification extension. Currently, only **SubscribeType.BLUETOOTH** is supported, indicating subscription to notifications via Bluetooth. |
| addr | string | No | No | Unique identifier of the device. When **type** is set to **SubscribeType.BLUETOOTH**, the corresponding Bluetooth device address is specified. Example: "11:22:33:AA:BB:FF". |

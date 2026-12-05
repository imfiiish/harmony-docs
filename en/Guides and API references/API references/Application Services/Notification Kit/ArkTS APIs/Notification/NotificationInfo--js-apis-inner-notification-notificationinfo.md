---
title: "NotificationInfo"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-notification-notificationinfo
fileName: js-apis-inner-notification-notificationinfo
lang: en
section: "Guides and API references > API references > Application Services > Notification Kit > ArkTS APIs > Notification"
updated: "2026-12-02 11:55:16"
---
# NotificationInfo

Defines the notification information in the [onReceiveMessage](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-notificationsubscriberextensionability#onreceivemessage) callback of the [notification subscription](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/notification-glossary#notification-subscription) extension ability.

The initial APIs of this module are supported since API version 22. Newly added APIs will be marked with a superscript to indicate their earliest API version.

#### NotificationInfo

**System capability**: SystemCapability.Notification.Notification

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| hashCode | string | Yes | No | Unique identifier of the notification. |
| notificationSlotType | [notificationManager.SlotType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-notificationmanager#slottype) | Yes | No | Type of the [notification slot](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/notification-glossary#notification-slot), which identifies the channel category to which the notification belongs (for example, social communication and service reminder). Different slot types correspond to different reminder modes. |
| content | [NotificationExtensionContent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-notification-notificationextensioncontent) | Yes | No | [Notification content](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/notification-glossary#notification-content), including the title and body of the notification. |
| bundleName | string | Yes | No | Bundle name of the application that creates the notification. |
| appIndex | number | Yes | No | Index of the application clone that creates the notification. It takes effect only for application clones. |
| appName | string | Yes | Yes | Name of the application that creates the notification. |
| deliveryTime | number | Yes | Yes | Timestamp when the notification is published. Data format: timestamp. Unit: milliseconds. |
| groupName | string | Yes | Yes | Name of the notification group. |

---
title: "NotificationFlags"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-notification-notificationflags
fileName: js-apis-inner-notification-notificationflags
lang: en
section: "Guides and API references > API references > Application Services > Notification Kit > ArkTS APIs > Notification"
updated: "2026-12-02 11:55:15"
---
# NotificationFlags

Describes the [notification flags](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/notification-glossary#notification-flags). An application can use NotificationFlags to reduce the notification reminder methods as needed.

The initial APIs of this module are supported since API version 8. Newly added APIs will be marked with a superscript to indicate their earliest API version.

#### NotificationFlags

Describes the [notification flags](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/notification-glossary#notification-flags).

**System capability**: SystemCapability.Notification.Notification

| Name | Type | Read Only | Optional | Description |
| --- | --- | --- | --- | --- |
| soundEnabled | [NotificationFlagStatus](#notificationflagstatus11) | No | Yes | Settings of sound for the notification. The default value is **TYPE_NONE**. This parameter becomes writable starting from API version 23. Only [TYPE_CLOSE](#notificationflagstatus11) takes effect. |
| vibrationEnabled | [NotificationFlagStatus](#notificationflagstatus11) | No | Yes | Settings of vibration for the notification. The default value is **TYPE_NONE**. This parameter becomes writable starting from API version 23. Only [TYPE_CLOSE](#notificationflagstatus11) takes effect. |
| bannerEnabled23+ | [NotificationFlagStatus](#notificationflagstatus11) | No | Yes | Settings of banner for the notification. The default value is **TYPE_NONE**. Only [TYPE_CLOSE](#notificationflagstatus11) takes effect. |
| lockScreenEnabled23+ | [NotificationFlagStatus](#notificationflagstatus11) | No | Yes | Settings of screen lock for the notification. The default value is **TYPE_NONE**. Only [TYPE_CLOSE](#notificationflagstatus11) takes effect. |

#### NotificationFlagStatus11+

Enumerates the notification flag states.

**System capability**: SystemCapability.Notification.Notification

| Name | Value | Description |
| --- | --- | --- |
| TYPE_NONE | 0 | Default flag when no flag is set. It has the same effect as **TYPE_OPEN**. |
| TYPE_OPEN | 1 | The notification flag is enabled. |
| TYPE_CLOSE | 2 | The notification flag is disabled. |

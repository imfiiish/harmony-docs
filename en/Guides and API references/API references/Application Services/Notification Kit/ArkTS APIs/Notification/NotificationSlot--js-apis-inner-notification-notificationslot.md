---
title: "NotificationSlot"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-notification-notificationslot
fileName: js-apis-inner-notification-notificationslot
lang: en
section: "Guides and API references > API references > Application Services > Notification Kit > ArkTS APIs > Notification"
updated: "2026-12-02 11:55:16"
---
# NotificationSlot

Describes the [notification slot](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/notification-glossary#notification-slot). Different notification slots have different [notification reminder modes](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/notification-glossary#notification-reminder-mode).

The initial APIs of this module are supported since API version 7. Newly added APIs will be marked with a superscript to indicate their earliest API version.

#### NotificationSlot

**System capability**: SystemCapability.Notification.Notification

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| notificationType11+ | [notificationManager.SlotType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-notificationmanager#slottype) | No | Yes | Slot type. Different slot types have different [notification reminder modes](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/notification-glossary#notification-reminder-mode). |
| enabled9+ | boolean | Yes | Yes | Whether to allow publishing notifications of this [notification slot](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/notification-glossary#notification-slot) type. - **true**: publishing notifications is allowed. - **false**: publishing notifications is prohibited. |
| notificationLevel20+ | [notificationManager.SlotLevel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-notificationmanager#slotlevel) | No | Yes | Notification level, which is used to describe the display priority and alert intensity of notifications of this slot type. |
| desc | string | No | Yes | Description of the notification slot. The size cannot exceed 243 bytes, and the excess part will be truncated. |
| badgeFlag | boolean | No | Yes | Whether to display the badge. The default value is **true**. - **true**: Display the badge. - **false**: Do not display the badge. |
| bypassDnd | boolean | No | Yes | Whether to bypass [Do Not Disturb mode](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/notification-glossary#do-not-disturb-mode) in the system. The default value is **false**. - **true**: bypasses Do Not Disturb mode, and notifications are still sent in Do Not Disturb mode. - **false**: does not bypass Do Not Disturb mode, and notifications are not sent in Do Not Disturb mode. |
| vibrationEnabled | boolean | No | Yes | Whether to enable vibration. The default value is **false**. - **true**: yes. - **false**: no. |
| sound | string | No | Yes | File name of the [customized ringtone](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/notification-glossary#customized-ringtone) for notifications of this slot. The file is stored in the resources/rawfile directory and supports formats such as m4a, aac, mp3, ogg, wav, flac, and amr. The size cannot exceed 243 bytes, and the excess part is truncated. |
| lightEnabled | boolean | No | Yes | Whether to enable the light. The default value is **false**. - **true**: yes. - **false**: no. |
| type(deprecated) | [notification.SlotType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-notification#slottype) | No | Yes | Slot type. This parameter is supported since API version 7 and deprecated since API version 11. It is recommended to use **notificationType** instead. |
| level(deprecated) | [notification.SlotLevel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-notification#slotlevel) | No | Yes | Notification level. This parameter is supported since API version 7 and deprecated since API version 20. It is recommended to use **notificationLevel** instead. |
| lockscreenVisibility | number | No | Yes | Mode for displaying the notification on the lock screen. Not supported currently. |
| lightColor | number | No | Yes | Indicator color of the notification. Not supported currently. |
| vibrationValues | Array<number> | No | Yes | Vibration mode of the notification. Not supported currently. |

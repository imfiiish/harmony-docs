---
title: "NotificationExtensionContent"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-notification-notificationextensioncontent
fileName: js-apis-inner-notification-notificationextensioncontent
lang: en
section: "Guides and API references > API references > Application Services > Notification Kit > ArkTS APIs > Notification"
updated: "2026-12-02 11:55:15"
---
# NotificationExtensionContent

The **NotificationExtensionContent** module describes the notification extension content.

The initial APIs of this module are supported since API version 22. Newly added APIs will be marked with a superscript to indicate their earliest API version.

#### NotificationExtensionContent

**System capability**: SystemCapability.Notification.Notification

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| title | string | No | No | Notification title. It cannot be an empty string. The size cannot exceed 1024 bytes, and any excess will be truncated. |
| text | string | No | No | Notification body content. It cannot be an empty string. The size cannot exceed 3072 bytes, and any excess will be truncated. |

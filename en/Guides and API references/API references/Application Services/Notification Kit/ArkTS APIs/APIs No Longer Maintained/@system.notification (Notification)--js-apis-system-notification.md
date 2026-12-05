---
title: "@system.notification (Notification)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-system-notification
fileName: js-apis-system-notification
lang: en
section: "Guides and API references > API references > Application Services > Notification Kit > ArkTS APIs > APIs No Longer Maintained"
updated: "2026-12-02 11:55:12"
---
# @system.notification (Notification)

- The APIs of this module are no longer maintained since API version 7. You are advised to use [@ohos.notification (Notification)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-notification).
- The initial APIs of this module are supported since API version 3. Newly added APIs will be marked with a superscript to indicate their earliest API version.

#### Modules to Import

```
import notification from '@system.notification';
```

#### ActionResult

**System capability**: SystemCapability.Notification.Notification

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| bundleName | string | Yes | Name of the application bundle to which the notification will be redirected after being clicked. |
| abilityName | string | Yes | Name of the application ability to which the notification will be redirected after being clicked. |
| uri | string | No | URI of the page to be redirected to. |

#### ShowNotificationOptions

**System capability**: SystemCapability.Notification.Notification

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| contentTitle | string | No | Notification title. |
| contentText | string | No | [Notification content](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/notification-glossary#notification-content). |
| clickAction(deprecated) | [ActionResult](#actionresult) | No | Action triggered when the notification is tapped. This API is deprecated since API version 7. |

#### notification.show

show(options?: ShowNotificationOptions): void

Displays a notification.

**System capability**: SystemCapability.Notification.Notification

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| options | [ShowNotificationOptions](#shownotificationoptions) | No | Options for displaying the notification, including the notification title, notification content, and the action triggered when the notification is tapped. |

**Example**

```
let notificationObj: notification = {
  show() {
    notification.show({
      contentTitle: 'title info',
      contentText: 'text',
      clickAction: {
        bundleName: 'com.example.testapp',
        abilityName: 'notificationDemo',
        uri: '/path/to/notification'
      }
    });
  }
}
```

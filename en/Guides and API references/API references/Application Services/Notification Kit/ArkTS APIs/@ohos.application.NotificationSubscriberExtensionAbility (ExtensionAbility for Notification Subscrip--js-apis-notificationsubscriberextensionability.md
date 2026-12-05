---
title: "@ohos.application.NotificationSubscriberExtensionAbility (ExtensionAbility for Notification Subscription)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-notificationsubscriberextensionability
fileName: js-apis-notificationsubscriberextensionability
lang: en
section: "Guides and API references > API references > Application Services > Notification Kit > ArkTS APIs"
updated: "2026-12-02 11:55:01"
---
# @ohos.application.NotificationSubscriberExtensionAbility (ExtensionAbility for Notification Subscription)

NotificationSubscriberExtensionAbility is the base class of the [notification subscription](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/notification-glossary#notification-subscription) extension ability, providing notification subscription related capabilities. Third-party wearable applications (such as companion applications for watches) implement callback logic by inheriting from this class, receive notification information when a notification is published on the local device and forward it to the wearable device over Bluetooth. When a local notification is canceled, they receive the cancellation callback and forward it to the wearable device to delete the corresponding notification.

Use this module when your wearable application needs to obtain local notifications and sync them to a paired wearable device. This module is used together with the **notificationExtensionSubscription** module. This module is responsible for receiving and processing notification data in callbacks, while the **notificationExtensionSubscription** module is responsible for management operations such as authorization, subscription, and unsubscription.

The initial APIs of this module are supported since API version 22. Newly added APIs will be marked with a superscript to indicate their earliest API version.

The APIs of this module can be used only in the stage model.

#### Modules to Import

```
import { notificationExtensionSubscription, NotificationSubscriberExtensionAbility } from '@kit.NotificationKit';
```

#### NotificationSubscriberExtensionAbility

**System capability**: SystemCapability.Notification.Notification

#### Attributes

**System capability**: SystemCapability.Notification.Notification

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| context | [NotificationSubscriberExtensionContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-notificationsubscriberextensioncontext) | No | No | Context for the NotificationSubscriberExtensionAbility. |

#### onDestroy

onDestroy(): void

Triggered when the [notification subscription](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/notification-glossary#notification-subscription) extension is destroyed.

**System capability**: SystemCapability.Notification.Notification

**Example**:

```
const TAG = 'NotificationSubscriberExtAbility';

export default class NotificationSubscriberExtAbility extends NotificationSubscriberExtensionAbility {
  onDestroy(): void {
    console.info(`${TAG} onDestroy`);
  }
}
```

#### onReceiveMessage

onReceiveMessage(notificationInfo: NotificationInfo): void

Called when a notification is received.

**System capability**: SystemCapability.Notification.Notification

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| notificationInfo | [NotificationInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-notification-notificationinfo) | Yes | Callback information about the notification received in the notification subscription extension ability. |

**Example**:

```
const TAG = 'NotificationSubscriberExtAbility';

export default class NotificationSubscriberExtAbility extends NotificationSubscriberExtensionAbility {
  onReceiveMessage(notificationInfo: notificationExtensionSubscription.NotificationInfo): void {
    console.info(`${TAG} onReceiveMessage. notificationInfo: ${JSON.stringify(notificationInfo)}`);
  }
}
```

#### onCancelMessages

onCancelMessages(hashCodes: Array<string>): void

Called when notifications are canceled.

**System capability**: SystemCapability.Notification.Notification

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| hashCodes | Array<string> | Yes | List of hash codes of the notifications to cancel, obtained through [onReceiveMessage](#onreceivemessage). |

**Example**:

```
const TAG = 'NotificationSubscriberExtAbility';

export default class NotificationSubscriberExtAbility extends NotificationSubscriberExtensionAbility {
  onCancelMessages(hashCodes: Array<string>): void {
    console.info(`${TAG} onCancelMessages. hashCodes: ${JSON.stringify(hashCodes)}`);
  }
}
```

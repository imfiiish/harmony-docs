---
title: "pushCommon"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/push-pushcommon
fileName: push-pushcommon
lang: en
section: "Guides and API references > API references > Application Services > Push Kit > ArkTS APIs"
updated: "2026-12-02 11:54:57"
---
# pushCommon

This module defines common APIs and enumerations related to Push Kit, providing support for core capabilities such as account binding, message receiving, and notification content replacement.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.Push.PushService

**Since:** 4.0.0(10)

#### Modules to Import

```
import { pushCommon } from '@kit.PushKit';
```

#### AppProfileType

Enumerated bound account types.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.Push.PushService

**Since:** 4.0.0(10)

| Name | Value | Description |
| --- | --- | --- |
| PROFILE_TYPE_OS_DISTRIBUTED_ACCOUNT | 1 | HUAWEI ID. |
| PROFILE_TYPE_APPLICATION_ACCOUNT | 2 | Application account. |

#### PushPayload

Transmits data from Push Kit to your app. This is the core API for Push Kit to transfer data. You can call [receiveMessage](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/push-pushservice#pushservicereceivemessage)() to receive data of messages such as notification messages and text-to-speech messages.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.Push.PushService

**Since:** 4.0.0(10)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| type | string | No | No | Type of the message sent to the ability. The options are as follows: **IM**: text-to-speech message **VoIP**: in-app call message **BACKGROUND**: background message **ALERT**: notification message **MDM**: MDM message (This type of messages is available only to MDM apps.) MDM messages are supported since API version 26.0.1. |
| data | string | No | No | Data transferred to the Ability. See [Value Example of data](#value-example-of-data) (formatted) for reference. |

#### Value Example of data

- When **type** is set to **IM**, a value example of **data** (formatted) is as follows:
  ```
  {
      "data": "extraData", // For details, please refer to ExtensionPayload.extraData.
      "header": {
          "token": "MA**"
      },
      "messageAction": 0,
      "notification": { // For details, please refer to ExtensionPayload.notification.
          "bigBody": "bigBodyXX",
          "bigTitle": "bigTitleXX",
          "body": "bodyXX",
  
          "image": "https://**/image**.png",
          "notifyId": -1,
          "title": "titleXX"
      }
  }
  ```
- When **type** is set to **VoIP**, a value example of **data** (formatted) is as follows:
  ```
  {
      "data": "extraData", // For details, please refer to VoIPCallPayload.extraData.
      "header": {
          "token": "MA**"
      }
  }
  ```
- When **type** is set to **BACKGROUND**, a value example of **data** (formatted) is as follows:
  ```
  {
      "data": "extraData", // For details, please refer to BackgroundPayload.extraData.
      "header": {
          "token": "MA**"
      }
  }
  ```
- When **type** is set to **ALERT**, you do not need to set the **data** parameter.
  ```
  {
      "data": "", // Pass an empty string.
      "header": {
          "token": "MA**"
      },
      "messageAction": 0,
      "notification": { // For details, please refer to AlertPayload.notification.
        "title": "Notification title",
        "body": "Notification body",
        "clickAction": {
          "actionType": 0
        },
        "image":"https://lf*******246.png"
      }
  }
  ```
- When **type** is set to **MDM**, a value example of **data** (formatted) is as follows:
  ```
  {
      "data": "data", // For details, please refer to MdmPayload.data.
      "header": {
          "token": "MA**"
      }
  }
  ```

#### RemoteNotificationInfo

Transfers text-to-speech message data received via [onReceiveMessage](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/push-remote-notification-extension-ability#onreceivemessage)() when your app is not running in the foreground. This API inherits from [PushPayload](#pushpayload).

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.Push.PushService

**Since:** 4.1.0(11)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| id | number | No | No | Notification ID. |
| type | string | No | No | Type of the message transferred to [RemoteNotificationExtensionAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/push-remote-notification-extension-ability). This parameter inherits from [PushPayload](#pushpayload). |
| data | string | No | No | Data transferred to [RemoteNotificationExtensionAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/push-remote-notification-extension-ability). This parameter inherits from [PushPayload](#pushpayload). |

#### RemoteNotificationContent

Returns the updated notification attributes such as the notification title and content after you receive and process [RemoteNotificationInfo](#remotenotificationinfo).

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.Push.PushService

**Since:** 4.1.0(11)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| title | string | No | Yes | Title of an extended notification, which will be used as [title](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-notification-notificationcontent#notificationbasiccontent) in the **NotificationRequest** object when a notification is published. **Note:** The **title** parameter is optional since version 5.0.0(12). |
| text | string | No | Yes | Content of an extended notification, which will be used as [text](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-notification-notificationcontent#notificationbasiccontent) in the **NotificationRequest** object when a notification is published. **Note:** The **text** parameter is optional since version 5.0.0(12). |
| overlayIcon | image.[PixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-pixelmap) | No | Yes | Overlay icon of an extended notification, which will be used as [overlayIcon](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-notification-notificationrequest#notificationrequest-1) in the **NotificationRequest** object when a notification is published. **Note:** It is recommended that the image width x height be less than 128 x 128 pixels. Images larger than 49,152 pixels will not be displayed. |
| badgeNumber | number | No | Yes | Increment of the badge number. The value must be an integer. If the value is less than or equal to 0, the badge setting is ignored. The badge number is displayed on the app's home screen icon. This parameter will be used as [badgeNumber](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-notification-notificationrequest) in the **NotificationRequest** object when a notification is published. |
| setBadgeNumber | number | No | Yes | Badge number to be set. The value is an integer. If the value is less than or equal to 0, the badge is cleared. If this parameter and **badgeNumber** are both returned, this parameter takes precedence over **badgeNumber** and will be used as [setBadgeNumber](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-notificationmanager) in the **NotificationRequest** object when a notification is published. **Note:** Since: 5.0.0(12) |
| wantAgent | [RemoteWantAgent](#remotewantagent) | No | Yes | Replaceable data on a tap event, which will be used as [wantAgent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-notification-notificationrequest) in the **NotificationRequest** object when a notification is published. |

#### RemoteWantAgent

Replaceable data on a tap event. When [RemoteNotificationContent](#remotenotificationcontent) is returned, you can call this API to implement custom notification tap actions, such as starting an ability.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.Push.PushService

**Since:** 4.1.0(11)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| abilityName | string | No | No | Custom page name. |
| parameters | Record<string, Object> | No | Yes | Data transferred to an app. |

#### VoIPInfo

In-app call message data, which inherits from [PushPayload](#pushpayload).

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.Push.PushService

**Since:** 4.1.0(11)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| callId | string | No | No | Unique ID of a call. |
| type | string | No | No | Inherited from [PushPayload](#pushpayload). |
| data | string | No | No | Inherited from [PushPayload](#pushpayload). |

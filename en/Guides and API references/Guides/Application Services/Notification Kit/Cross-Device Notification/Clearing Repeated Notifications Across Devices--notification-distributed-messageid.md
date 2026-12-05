---
title: "Clearing Repeated Notifications Across Devices"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/notification-distributed-messageid
fileName: notification-distributed-messageid
lang: en
section: "Guides and API references > Guides > Application Services > Notification Kit > Cross-Device Notification"
updated: "2026-12-02 11:48:45"
---
# Clearing Repeated Notifications Across Devices

Since API version 20, you can clear repeated notifications across devices to prevent users from being disturbed by notifications published through different ways (for example, notifications sent from a mobile phone to the current device are the same as those published by Push Kit).

#### Implementation Principles

When sending a notification, an application carries the unique identifier field [appMessageId](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-notification-notificationrequest#notificationrequest-1). After receiving notifications published through multiple channels, [distributed notification](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/notification-glossary#distributed-notification) determines based on this field, thereby implementing notification deduplication.

Only the first notification is displayed on the device. Duplicate notifications received later will be silently cleared and will not be displayed or notified.

**Figure 1** Process of notification deduplication in all scenarios

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/14/v3/1Ejlu_0iRr2OZ2Xc7d51ug/en-us_image_0000002828670365.png?HW-CC-KV=V1&HW-CC-Date=20261205T130502Z&HW-CC-Expire=31536000000&HW-CC-Sign=DAB19650AF1EC7D37389C26883105340A2BAB168EF305900BEF767CB36753545)

#### Constraints

- You must ensure the uniqueness of appMessageId. The same notification must retain the same value for this field across all device form factors.
- This field is only valid within 24 hours after the notification is published. It becomes invalid after 24 hours or when the device is restarted.

#### Available APIs

| **API** | **Description** | **Description** |
| --- | --- | --- |
| [publish](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-notificationmanager#notificationmanagerpublish-1)(request: NotificationRequest): Promise<void> | Publishes a notification. | For details, see the description of the **appMessageId** field in the [NotificationRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-notification-notificationrequest) object. |

#### How to Develop

1. Import the related modules.
  ```
  import { notificationManager } from '@kit.NotificationKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  ```
2. Publish a notification that contains the **appMessageId** field.
  ```
  // publish callback
  let publishCallback = (err: BusinessError): void => {
    if (err) {
      console.error(`Failed to publish notification. Code is ${err.code}, message is ${err.message}`);
    } else {
      console.info(`Succeeded in publishing notification.`);
    }
  };
  // NotificationRequest object
  let notificationRequest: notificationManager.NotificationRequest = {
    id: 1,
    content: {
      notificationContentType: notificationManager.ContentType.NOTIFICATION_CONTENT_BASIC_TEXT,
      normal: {
        title: 'test_title',
        text: 'test_text',
        additionalText: 'test_additionalText'
      }
    },
    appMessageId: 'test_appMessageId_1'
  };
  notificationManager.publish(notificationRequest, publishCallback);
  ```

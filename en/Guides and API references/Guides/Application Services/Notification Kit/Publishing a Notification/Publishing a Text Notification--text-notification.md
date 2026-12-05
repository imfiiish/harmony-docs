---
title: "Publishing a Text Notification"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/text-notification
fileName: text-notification
lang: en
section: "Guides and API references > Guides > Application Services > Notification Kit > Publishing a Notification"
updated: "2026-12-02 11:48:34"
---
# Publishing a Text Notification

You can publish text notifications to send SMS messages, alert messages, and more. There are two types of text notifications: normal text and multi-line text.

**Table 1** Basic notification content types

| Type | Description |
| --- | --- |
| NOTIFICATION_CONTENT_BASIC_TEXT | Normal text notification. |
| NOTIFICATION_CONTENT_MULTILINE | Multi-line text notification. |

#### Available APIs

The following table describes the APIs for notification publication. The details of a notification to publish can be specified through the input parameter [NotificationRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-notification-notificationrequest#notificationrequest-1), including the [notification content](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/notification-glossary#notification-content), notification ID, notification channel type, and notification publication time.

| Name | Description |
| --- | --- |
| publish(request: NotificationRequest, callback: AsyncCallback<void>): void | Publishes a notification. |

#### How to Develop

1. Import the module.
  ```
  import { notificationManager } from '@kit.NotificationKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  
  const TAG: string = '[PublishOperation]';
  const DOMAIN_NUMBER: number = 0xFF00;
  ```
2. Create a **NotificationRequest** object and publish a progress notification.
  - A normal text notification consists of the **title**, **text**, and **additionalText** fields. For details, see [NotificationBasicContent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-notification-notificationcontent#notificationbasiccontent).
    ```
    let notificationRequest: notificationManager.NotificationRequest = {
      id: 1,
      content: {
        notificationContentType: notificationManager.ContentType.NOTIFICATION_CONTENT_BASIC_TEXT, // Basic notification
        normal: {
          title: 'test_title',
          text: 'test_text',
          additionalText: 'test_additionalText',
        }
      }
    };
    notificationManager.publish(notificationRequest, (err: BusinessError) => {
      if (err) {
        hilog.error(DOMAIN_NUMBER, TAG,
          `Failed to publish notification. Code is ${err.code}, message is ${err.message}`);
        return;
      }
      hilog.info(DOMAIN_NUMBER, TAG, 'Succeeded in publishing notification.');
    });
    ```
  - In addition to the fields in the normal text notification, the multi-line text notification provides the **lines**, **briefText**, and **longTitle** fields. For details, see [NotificationMultiLineContent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-notification-notificationcontent#notificationmultilinecontent).
    ```
    let notificationRequest: notificationManager.NotificationRequest = {
      id: 3,
      content: {
        notificationContentType: notificationManager.ContentType.NOTIFICATION_CONTENT_MULTILINE, // Multi-line text notification
        multiLine: {
          title: 'test_multi_line_title',
          text: 'test_text',
          briefText: 'test_briefText',
          longTitle: 'test_longTitle',
          lines: ['line_01', 'line_02', 'line_03'],
        }
      }
    };
    // Publish the notification.
    notificationManager.publish(notificationRequest, (err: BusinessError) => {
      if (err) {
        hilog.error(DOMAIN_NUMBER, TAG,
          `Failed to publish notification. Code is ${err.code}, message is ${err.message}`);
        return;
      }
      hilog.info(DOMAIN_NUMBER, TAG, 'Succeeded in publishing notification.');
    });
    ```

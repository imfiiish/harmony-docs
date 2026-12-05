---
title: "Publishing Common Events"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/common-event-publish
fileName: common-event-publish
lang: en
section: "Guides and API references > Guides > System > Basic Functions > Basic Services Kit > Process and Thread Communication > Using Common Events for IPC"
updated: "2026-12-02 11:53:29"
---
# Publishing Common Events

#### When to Use

You can use [publish()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-commoneventmanager#commoneventmanagerpublish) to publish a common event, which can carry data for subscribers to parse and process.

Subscribers can receive sticky common events that have been sent. However, they must subscribe to common events of other types before receiving them. For details about subscription, see [Subscribing to Common Events](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/common-event-subscription).

#### Available APIs

For details about the API, see [commonEventManager.publish](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-commoneventmanager#commoneventmanagerpublish).

| API | Description |
| --- | --- |
| publish(event: string, callback: AsyncCallback<void>) | Publishes a common event. |
| publish(event: string, options: [CommonEventPublishData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-commonevent-commoneventpublishdata), callback: AsyncCallback<void>) | Publishes a common event with given properties. |

#### Publishing a Common Event That Does Not Carry Information

Common events that do not carry information can be published only as unordered common events.

1. Import the related modules.
  ```
  import { BusinessError, commonEventManager } from '@kit.BasicServicesKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  
  const TAG: string = 'ProcessModel';
  const DOMAIN_NUMBER: number = 0xFF00;
  ```
2. Pass in the common event name and callback, and publish the event.
  ```
  // Publish the common event. Replace the event field with the actual event name.
  commonEventManager.publish('event', (err: BusinessError) => {
    if (err) {
      hilog.error(DOMAIN_NUMBER, TAG,
        `Publish failed, code is ${JSON.stringify(err.code)}, message is ${JSON.stringify(err.message)}`);
    } else {
      // ...
      hilog.info(DOMAIN_NUMBER, TAG, `Publish success`);
    }
  });
  ```

#### Publishing a Common Event That Carries Information

Common events that carry information can be published as unordered, ordered, and sticky common events, which are specified by the **isOrdered** and **isSticky** fields of [CommonEventPublishData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-commonevent-commoneventpublishdata).

1. Import the related modules.
  ```
  import { BusinessError, commonEventManager } from '@kit.BasicServicesKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  
  const TAG: string = 'ProcessModel';
  const DOMAIN_NUMBER: number = 0xFF00;
  ```
2. Create the public event information to publish.
  ```
  // Information of a common event.
  let options: commonEventManager.CommonEventPublishData = {
    code: 1, // Initial code of the common event.
    data: 'initial data', // Initial data of the common event.
  };
  ```
3. Pass in the common event name, information of the common event, and callback, and publish the event.
  ```
  // Publish the common event. Replace the event field with the actual event name.
  commonEventManager.publish('event', options, (err: BusinessError) => {
    if (err) {
      hilog.error(DOMAIN_NUMBER, TAG,
        `Failed to publish common event. Code is ${err.code}, message is ${err.message}`);
    } else {
      // ...
      hilog.info(DOMAIN_NUMBER, TAG, `Succeeded in publishing common event.`);
    }
  });
  ```

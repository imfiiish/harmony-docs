---
title: "Subscribing to Common Events in Dynamic Mode"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/common-event-subscription
fileName: common-event-subscription
lang: en
section: "Guides and API references > Guides > System > Basic Functions > Basic Services Kit > Process and Thread Communication > Using Common Events for IPC"
updated: "2026-12-02 11:53:27"
---
# Subscribing to Common Events in Dynamic Mode

#### When to Use

Dynamic subscription means that an application subscribes to a common event while it is running. During the running period, if a subscribed event is published, the application that subscribes to this event will receive the event and the parameters carried by it.

For example, if an application expects to be notified of low battery so that it can reduce power consumption accordingly when running, then the application can subscribe to the low-battery event. Upon receiving the event, the application can close some unnecessary tasks to reduce power consumption.

To subscribe to some system common events, you need to [apply for permissions](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/determine-application-mode) first. For the permissions required for subscribing to these events, see [System-Defined Common Events](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/commoneventmanager-definitions).

The lifecycle of the subscriber object needs to be managed by the application. If the subscriber object is no longer used, [unsubscribe from it in dynamic mode](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/common-event-unsubscription) to destroy and release it. This way avoids subscription failures of other services and memory leakage when the number of intra-process subscribers exceeds 200.

The callback of common events in dynamic subscription mode is affected by the application status. When the application is in the background, the callback cannot receive common events subscribed dynamically. When the application is switched from the background to the foreground, the callback can receive common events listened for within 30 seconds before the switch.

Common events between the main application and the cloned application are isolated from each other, that is, they cannot receive the common events mutually.

#### Available APIs

For details about the APIs, see [@ohos.commonEventManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-commoneventmanager).

| API | Description |
| --- | --- |
| [createSubscriber](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-commoneventmanager#commoneventmanagercreatesubscriber)(subscribeInfo: CommonEventSubscribeInfo, callback: AsyncCallback<CommonEventSubscriber>): void | Creates a subscriber. This API uses an asynchronous callback to return the result. |
| [createSubscriber](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-commoneventmanager#commoneventmanagercreatesubscriber-1)(subscribeInfo: CommonEventSubscribeInfo): Promise<CommonEventSubscriber> | Creates a subscriber. This API uses a promise to return the result. |
| [subscribe](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-commoneventmanager#commoneventmanagersubscribe)(subscriber: CommonEventSubscriber, callback: AsyncCallback<CommonEventData>): void | Subscribes to common events. |

#### How to Develop

1. Import the related modules.
  ```
  import { BusinessError, commonEventManager } from '@kit.BasicServicesKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  
  const TAG: string = 'ProcessModel';
  const DOMAIN_NUMBER: number = 0xFF00;
  ```
2. Create a **subscribeInfo** object. For details about the data types and parameters of the object, see [CommonEventSubscribeInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-commonevent-commoneventsubscribeinfo).
  - Custom common events: defined by applications.
    ```
    // Used to save the created subscriber object for subsequent subscription and unsubscription.
    let subscriberCustom: commonEventManager.CommonEventSubscriber | null = null;
    // Subscriber information. Replace the 'event' field with the actual event name.
    let subscribeInfoCustom: commonEventManager.CommonEventSubscribeInfo = {
      events: ['event']  // Subscribe to a custom common event.
    };
    ```
  - System common events: common events defined within the CES. Currently, only system applications and system services are allowed to publish them, such as common events for HAP installation, update, and uninstallation. For the currently supported system common events, see [System-Defined Common Events](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/commoneventmanager-definitions).
    ```
    // Used to save the created subscriber object for subsequent subscription and unsubscription.
    let subscriberSystem: commonEventManager.CommonEventSubscriber | null = null;
    // Subscriber information. Use the corresponding common event as required.
    let subscribeInfoSystem: commonEventManager.CommonEventSubscribeInfo = {
      events: [commonEventManager.Support.COMMON_EVENT_SCREEN_OFF]  // Subscribe to the screen-off event.
    };
    ```
3. Create a subscriber object and save the returned object for subsequent operations such as subscription, unsubscription, and event callback.
  ```
  // Callback for subscriber creation.
  commonEventManager.createSubscriber(subscribeInfoCustom,
    (err: BusinessError, data: commonEventManager.CommonEventSubscriber) => {
      if (err) {
        hilog.error(DOMAIN_NUMBER, TAG,
          `Failed to create subscriber. Code is ${err.code}, message is ${err.message}`);
        return;
      }
      hilog.info(DOMAIN_NUMBER, TAG, 'Succeeded in creating subscriber.');
      subscriberCustom = data;
    })
  ```
4. Create a subscription callback, which is triggered when an event is received. The data returned in the subscription callback contains information such as the common event name and data carried by the publisher. For details about the data types and parameters of the common event data, see [CommonEventData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-commonevent-commoneventdata).
  ```
  // Callback for common event subscription.
  if (subscriberCustom !== null) {
    commonEventManager.subscribe(subscriberCustom,
      (err: BusinessError, data: commonEventManager.CommonEventData) => {
        if (err) {
          hilog.error(DOMAIN_NUMBER, TAG,
            `Failed to subscribe common event. Code is ${err.code}, message is ${err.message}`);
          return;
        }
        hilog.info(DOMAIN_NUMBER, TAG, `Succeeded in subscribing, data is ${JSON.stringify(data)}`);
      })
  } else {
    hilog.error(DOMAIN_NUMBER, TAG, `Need create subscriber`);
  }
  ```

#### Sample Code

- Subscribing to and Publishing Common Events

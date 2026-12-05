---
title: "Unsubscribing from Common Events in Dynamic Mode"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/common-event-unsubscription
fileName: common-event-unsubscription
lang: en
section: "Guides and API references > Guides > System > Basic Functions > Basic Services Kit > Process and Thread Communication > Using Common Events for IPC"
updated: "2026-12-02 11:53:28"
---
# Unsubscribing from Common Events in Dynamic Mode

#### When to Use

After a service is finished in the dynamic mode, the subscriber should proactively unsubscribe from the event. You can call [unsubscribe()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-commoneventmanager#commoneventmanagerunsubscribe) to unsubscribe from a common event that is no longer required.

#### Available APIs

| API | Description |
| --- | --- |
| [unsubscribe](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-commoneventmanager#commoneventmanagerunsubscribe)(subscriber: CommonEventSubscriber, callback?: AsyncCallback<void>) | Unsubscribes from a common event. |

#### How to Develop

1. Import the related modules.
  ```
  import { BusinessError, commonEventManager } from '@kit.BasicServicesKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  
  const TAG: string = 'ProcessModel';
  const DOMAIN_NUMBER: number = 0xFF00;
  ```
2. Subscribe to an event by following the procedure described in [Subscribing to Common Events in Dynamic Mode](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/common-event-subscription).
3. Call [unsubscribe()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-commoneventmanager#commoneventmanagerunsubscribe) in **CommonEvent** to unsubscribe from an event.
  ```
  // subscriberCustom is the subscriber object created when subscribing to events.
  if (subscriberCustom !== null) {
    commonEventManager.unsubscribe(subscriberCustom, (err: BusinessError) => {
      if (err) {
        hilog.error(DOMAIN_NUMBER, TAG,
          `Failed to unsubscribe. code is ${err.code}, message is ${err.message}`);
      } else {
        hilog.info(DOMAIN_NUMBER, TAG, `Succeeded in unsubscribing.`);
        subscriberCustom = null;
      }
    })
  }
  ```

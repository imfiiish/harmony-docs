---
title: "User Preferences"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/i18n-user-preferences
fileName: i18n-user-preferences
lang: en
section: "Guides and API references > Guides > Application Framework > Localization Kit > Application Internationalization > Language and User Preferences"
updated: "2026-12-02 11:50:47"
---
# User Preferences

#### Use Cases

In addition to system locales and preferred application languages, the system also allows for user preference settings. The user preferences currently supported include local digit usage and 12/24-hour time format. User preference settings are saved to system locales and application preferred languages as part of the internationalization feature.

#### How to Develop

The development procedure is as follows. For details about how to use related APIs, see [System](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-i18n#system9).

1. Import the required module.
  ```
  import { i18n } from '@kit.LocalizationKit';
  import { BusinessError, commonEventManager } from '@kit.BasicServicesKit';
  ```
2. Usage scenarios.

- Obtain user preferences.
  ```
  // Check whether use of local digits is enabled.
  let usingLocalDigit: boolean = i18n.System.getUsingLocalDigit();
  
  // Check whether use of the 24-hour time format is enabled.
  let is24HourClock: boolean = i18n.System.is24HourClock();
  
  // Subscribe to COMMON_EVENT_TIME_CHANGED events to detect system time format changes.
  let timeSubscriber: commonEventManager.CommonEventSubscriber; // Used to store the successfully created subscriber object for subsequent subscription and unsubscription operations.
  let timeSubscribeInfo: commonEventManager.CommonEventSubscribeInfo = {
    events: [commonEventManager.Support.COMMON_EVENT_TIME_CHANGED]
  };
  // Create a subscriber.
  commonEventManager.createSubscriber(timeSubscribeInfo)
    .then((commonEventSubscriber: commonEventManager.CommonEventSubscriber) => {
      console.info('CreateSubscriber');
      timeSubscriber = commonEventSubscriber;
      commonEventManager.subscribe(timeSubscriber, (err, data) => {
        if (err) {
          console.error(`Failed to subscribe common event. error code: ${err.code}, message: ${err.message}.`);
          return;
        }
        // Distinguish between system time and system time format changes.
        if (data.data != undefined && data.data == '24HourChange') {
          console.info('The subscribed event has occurred.'); // Executed when the system time format changes.
        }
      })
    })
    .catch((err: BusinessError) => {
      console.error(`CreateSubscriber failed, code is ${err.code}, message is ${err.message}`);
    });
  ```

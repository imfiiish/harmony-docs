---
title: "Adding a WantAgent Object to a Notification"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/notification-with-wantagent
fileName: notification-with-wantagent
lang: en
section: "Guides and API references > Guides > Application Services > Notification Kit > Publishing a Notification"
updated: "2026-12-02 11:49:09"
---
# Adding a WantAgent Object to a Notification

An application requests [WantAgent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-wantagent) from Ability Kit and encapsulates it into the notification. When a notification is published, the user may tap a message or a button in the notification panel to start the target application or publish a common event.

The following figure shows a notification carrying action buttons.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/be/v3/Y4dGk0NuQRGuP4de1dXQmA/en-us_image_0000002800270474.png?HW-CC-KV=V1&HW-CC-Date=20261205T130502Z&HW-CC-Expire=31536000000&HW-CC-Sign=C3D5BB8F1840F1D78D4E34DDE6758C96656CA321FE256DE7B4C04D847775BC32)

#### Working Principles

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cc/v3/Uh_27fj4QyWr4xU6ZCpbGQ/en-us_image_0000002800110538.png?HW-CC-KV=V1&HW-CC-Date=20261205T130502Z&HW-CC-Expire=31536000000&HW-CC-Sign=28CC834F986AD1E42539166FBA9C0E376F1D394A44CF584EE3ED83DF1F23C340)

#### Available APIs

| **API** | **Description** |
| --- | --- |
| [publish](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-notificationmanager#notificationmanagerpublish-1)(request: NotificationRequest): Promise<void> | Publishes a notification. |
| [getWantAgent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-wantagent#wantagentgetwantagent)(info: WantAgentInfo, callback: AsyncCallback<WantAgent>): void | Creates a **WantAgent** object. |

#### How to Develop

1. Import the modules.
  ```
  import { notificationManager } from '@kit.NotificationKit';
  import { wantAgent, WantAgent } from '@kit.AbilityKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  
  const TAG: string = '[PublishOperation]';
  const DOMAIN_NUMBER: number = 0xFF00;
  ```
2. Create a **WantAgentInfo** object.
  Scenario 1: Create a [WantAgentInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-wantagent-wantagentinfo) object for starting a UIAbility.
  ```
  let wantAgentObj: WantAgent | null = null; // Store the created WantAgent object for subsequent trigger actions.
  
  // Set the action type through operationType of WantAgentInfo.
  let wantAgentInfo: wantAgent.WantAgentInfo = {
    wants: [
      {
        deviceId: '',
        bundleName: 'com.sample.eventnotification', // Use the actual bundle name.
        abilityName: 'EntryAbility', // Use the actual ability name.
        action: '',
        entities: [],
        uri: '',
        parameters: {}
      }
    ],
    actionType: wantAgent.OperationType.START_ABILITY,
    requestCode: 0,
    actionFlags: [wantAgent.WantAgentFlags.CONSTANT_FLAG]
  };
  ```
  Scenario 2: Create a [WantAgentInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-wantagent-wantagentinfo) object for publishing a [common event](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/common-event-overview).
  ```
  let wantAgentObj: WantAgent | null = null; // Store the created WantAgent object for subsequent trigger actions.
  
  // Set the action type through operationType of WantAgentInfo.
  let wantAgentInfo: wantAgent.WantAgentInfo = {
    wants: [
      {
        action: 'event_name', // Set the action name.
        parameters: {},
      }
    ],
    actionType: wantAgent.OperationType.SEND_COMMON_EVENT,
    requestCode: 0,
    actionFlags: [wantAgent.WantAgentFlags.CONSTANT_FLAG],
  };
  ```
3. Call [getWantAgent()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-wantagent#wantagentgetwantagent) to create a **WantAgent** object.
  ```
  // Create a WantAgent object.
  wantAgent.getWantAgent(wantAgentInfo, (err: BusinessError, data: WantAgent) => {
    if (err) {
      hilog.error(DOMAIN_NUMBER, TAG,
        `Failed to get want agent. Code is ${err.code}, message is ${err.message}`);
      return;
    }
    hilog.info(DOMAIN_NUMBER, TAG, 'Succeeded in getting want agent.');
    wantAgentObj = data;
  
    // ...
  });
  ```
4. Create a **NotificationRequest** object and publish a notification carrying **WantAgent**.
  - If **WantAgent** is encapsulated in a notification message, you can tap the notification to trigger **WantAgent**. When the notification message contains **actionButtons**, tapping the notification first displays the **actionButtons**, and tapping the notification again triggers **WantAgent**.
  - If **WantAgent** is encapsulated in a [notification button](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/notification-glossary#notification-button), after you tap the notification, a notification button appears below the notification, and you can tap the button to trigger **WantAgent**.
  ```
  // Create the NotificationActionButton object.
  let actionButton: notificationManager.NotificationActionButton = {
    title: 'open_the_app',
    // Before using wantAgentObj, ensure that a value has been assigned to it (that is, step 3 is performed).
    // WantAgent of the notification buttons
    wantAgent: wantAgentObj!
  };
  
  // Create a NotificationRequest object.
  let notificationRequest: notificationManager.NotificationRequest = {
    content: {
      notificationContentType: notificationManager.ContentType.NOTIFICATION_CONTENT_BASIC_TEXT,
      normal: {
        title: 'one_button_notify',
        text: 'Click on this notification twice to open the app',
        additionalText: 'Test_AdditionalText',
      },
    },
    id: 6,
    // WantAgent of the notification
    wantAgent: wantAgentObj!,
    // Action buttons
    actionButtons: [actionButton],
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

#### Sample Code

- Customizing a notification

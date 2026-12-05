---
title: "Pushing Account-based Subscription Notifications"
source: https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/push-as-send-sub-noti
fileName: push-as-send-sub-noti
lang: en
section: "Development and testing > Atomic service development > Guides > Developing an Atomic Service with ArkTS > Atomic Service Development > Operations Fulfillment Capability Development > Push > Pushing Account-based Service Subscription Notifications"
updated: "2026-11-19 02:50:29"
---
# Pushing Account-based Subscription Notifications

#### Use Case

Once a user grants authorization to subscribe to a message template, your server can proactively call the service notification REST API to send a subscription notification (service notification) to the device where an account has been signed in.

#### Frequency Control

If a selected subscription template is of the one-time subscription type, the push count limit is subject to the number of times your atomic service has initiated a subscription and the user gives authorization. Your atomic service needs to ask for user authorization each time a subscription notification is sent. After a user selects the option **Always allow**, no pop-up will be displayed in subsequent [serviceNotification.requestSubscribeNotification](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/push-servicenotification#servicenotificationrequestsubscribenotification)() calls and the previous selection will be retained.

If a selected subscription template is of the long-term subscription type, the push count limit will be specified in the template details. Then your atomic service can deliver notifications multiple times within the period and frequency limit specified by the template, without requiring user subscription. For details, please refer to [Selecting a Subscription Template](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/push-as-service-noti#section880418143379).

#### How to Develop

The following is an example of pushing a subscription notification. For details, please refer to [Service Notification](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/push-api-service-noti).

```
// Request URL
POST https://push-api.cloud.huawei.com/v1/[projectId]/service_notification/send
 
// Request Header
Authorization: Bearer eyJr*****OiIx---****.eyJh*****iJodHR--***.QRod*****4Gp---****

// Request Body
{
  "msgId": "20240514ABCDE",
  "appId": "6**********972",
  "toOpenId": "A**********O",
  "templateId": "1**********2",
  "templateParams": {
    "thing_0": "To take number",
    "time_1": "May 30, 2024 13:00–14:00",
    "thing_2": "XX bank, XX branch"
  }
}
```

- [projectId]: project ID. To obtain the project ID, sign in to AppGallery Connect, click **Development and services**, click the desired project, and go to the **Project settings** page.
- Authorization: a character string in JWT format. You can obtain the value by referring to Authorization.
- msgId: message ID, which uniquely identifies a message and is set by your atomic service.
- appId: app ID of your atomic service. To obtain the app ID, sign in to AppGallery Connect, click Apps and atomic services, go to Release app > App information, and check the app ID.
- toOpenId: OpenID of a sign-in user. Use the OpenID reported by the device, or request the Account Kit server to obtain user information. For details about how to design and integrate the HUAWEI ID sign-in function, please refer to the account usage requirements of atomic services.
- templateId: subscription notification template ID, which must be the same as the value of entityId that the user has authorized. For details, please refer to How to Develop.
- templateParams: values used to replace placeholders in the subscription notification template.
  The following uses the door-to-door pickup notification template as an example.
  The parameters in **templateParams** are specified in the message template that you have selected for your atomic service. For details about the parameters, please refer to [Selecting a Subscription Template](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/push-as-service-noti#section880418143379).
  When configuring **templateParams**, ensure that all parameters selected in the template are set.

#### Actions to Be Triggered upon Message Tapping

#### Opening the Atomic Service Home Page or a Specified Page and Transferring Data upon Message Tapping

The following is an example of pushing a subscription notification. For details, please refer to [Service Notification](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/push-api-service-noti).

1. Pass the **data** field to **clickAction** and set **actionType** to **0** when sending a message.
  ```
  // Request URL
  POST https://push-api.cloud.huawei.com/v1/[projectId]/service_notification/send
   
  // Request Header
  Authorization: Bearer eyJr*****OiIx---****.eyJh*****iJodHR--***.QRod*****4Gp---**** 
  
  // Request Body
  {
    "msgId": "2**********80",
    "appId": "6**********972",
    "toOpenId": "A**********O",
    "templateId": "1**********2",
    "templateParams": {
      "thing_0": "N0001",
      "time_1": "April 27, 2024 22:22",
      "thing_2": "101 Software Avenue"
    },
    "clickAction": {
      "actionType": 0,
      "data": { "testKey": "testValue" }
  }
  ```
  - actionType: action triggered by a message tap. The value 0 indicates that the atomic service home page is opened by default.
    You can specify the **data** parameter to redirect to a specified page in the atomic service. For details, see [Starting a Specified Page of UIAbility](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/uiability-intra-device-interaction#starting-a-specified-page-of-uiability).
  - data: JSON data carried when a message is tapped. The data must be in key-value format and can contain a maximum of 1024 bytes. Example: {"key1": "value1", "key2": "value2"}
2. Obtaining data: When a message is tapped for the first time to access the atomic service page, obtain the message data in the [onCreate()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiability#oncreate) method. If the atomic service process exists, obtain the message data in the [onNewWant()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiability#onnewwant) method.
  Override the following code in the
  onCreate()
  method on the atomic service home page (usually the
  mainElement
  section in
  src/main/module.json5
  at the module level):
  ```
  import { UIAbility, Want } from '@kit.AbilityKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  
  export default class MainAbility extends UIAbility {
    onCreate(want: Want): void {
      // Obtain data transferred in the message.
      const data = want.parameters;
      hilog.info(0x0000, 'testTag', 'Succeeded in getting message data');
      // Process data based on the service scenario.
    }
  }
  ```
  Override the following code in the [onNewWant()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiability#onnewwant) method:
  ```
  import { UIAbility, Want } from '@kit.AbilityKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  
  export default class MainAbility extends UIAbility {
    onNewWant(want: Want): void {
      // Obtain data transferred in the message.
      const data = want.parameters;
      hilog.info(0x0000, 'testTag', 'Succeeded in getting message data');
      // Process data based on the service scenario.
    }
  }
  ```
  The **onNewWant()** method is available only in [singleton](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/uiability-launch-type#singleton) mode.
3. For an atomic service developed using the ASCF framework, pass startup parameters through **data** in **clickAction**. The content must be in the { ascfPara: [key: string]: Object } structure.
  The following is an example:
  ```
  {
    "clickAction": {
    "actionType": 0,
    "data": {
  "ascfPara": {
    "path" : "pages/index?key1=value1&key2=value2" // Specify the data {'key1':'value1', 'key2':'value2'} to be carried to redirect to the pages/index page.
  }      
    }
  }
  }
  ```
  The atomic service obtains startup parameters:
  You can obtain the passed startup parameters in the **onLaunch** or **onShow** lifecycle of the ASCF atomic service app, or in the **onLoad** lifecycle of the page.
  ```
  App({
    onLaunch(options) {      
      let path = options.path; // Example: pages/index
      let data = options.query; // Example: {'key1':'value1', 'key2':'value2'}
      console.info('data = ', data);
      console.info('path = ', path);
    }
    
    onShow(options) {      
      let path = options.path; // Example: pages/index
      let data = options.query; // Example: {'key1':'value1', 'key2':'value2'}
      console.info('data = ', data);
      console.info('path = ', path);
    }
  });
   
  Page({
             onLoad(query)
  {      
        console.info('query = ', query); // Example: {'key1':'value1', 'key2':'value2'}
  }
  });
  ```

For details about the service response codes, please refer to [Service Response Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/push-api-service-noti#service-response-codes).

#### Sample Code

You can refer to the [server-side sample code](https://gitee.com/harmonyos_samples/Push-kit-service-notification-sample-code-java) to complete integration and development. In addition, you can use the [self-service testing](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/push-as-service-self) function to simulate the scenario of pushing account-based subscription notifications from the server side and generate request payloads for constructing and sending requests.

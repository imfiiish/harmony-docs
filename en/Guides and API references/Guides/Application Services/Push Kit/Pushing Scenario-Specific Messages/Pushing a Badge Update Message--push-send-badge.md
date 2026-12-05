---
title: "Pushing a Badge Update Message"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/push-send-badge
fileName: push-send-badge
lang: en
section: "Guides and API references > Guides > Application Services > Push Kit > Pushing Scenario-Specific Messages"
updated: "2026-12-02 11:48:46"
---
# Pushing a Badge Update Message

#### Use Cases

Badge update messages apply only to multi-device badge synchronization scenarios for instant messaging apps. This function is mainly used to set the badge number of apps. The device displays only the badge on the home screen to remind users to check for in-app message updates.

#### Constraints

The function of pushing badge update messages supports phones, tablets, and PCs/2-in-1 devices. Starting from API version 26.0.1, cars are also supported.

#### Applying for Required Permissions

To push badge update messages, your app must apply for the message self-classification permission for instant messaging notifications. For details, please refer to [Message Self-Classification](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/push-apply-right#message-self-classification).

#### Frequency Control

**During the debugging phase**, the maximum number of test messages that can be pushed for each project every day is 1000. To send test messages, you need to set [testMessage](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/push-scenariozed-api-request-param#pushoptions) to **true**.

**After formal release**, the total number of messages that each app can push to a single device each day is subject to the [device-based message frequency control policy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/push-msg-freq-control#device-based-message-frequency-control). The message sending frequency is governed based on service scenarios and traffic. In cases where message sending is unnecessary or unreasonable, frequency limits will be applied.

#### Development Procedure

1. [Obtain a push token](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/push-get-token).
2. Call the REST API provided by Push Kit on your app server to push a badge update message. For details, please refer to the [function description for the API used to push scenario-specific messages](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/push-scenariozed-api-intro).
  - When sending a badge update message, [payload.notification](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/push-scenariozed-api-request-param#notification) cannot contain the **title** or **body** field.
  - An app can send badge update messages only after obtaining the message self-classification permission for instant messaging notifications. Such a message push request does not need to contain the **category** parameter.
  - Use the API request URL of the V3 version (https://push-api.cloud.huawei.com/v3/[projectId]/messages:send) to push messages.
  Example request:
  ```
  // Request URL
  POST "https://push-api.cloud.huawei.com/v3/[projectId]/messages:send"
  
  // Request header
  Content-Type: application/json
  Authorization: Bearer eyJr*****OiIx---****.eyJh*****iJodHR--***.QRod*****4Gp---****
  push-type: 0
  
  // Request body
  {
    "payload": {
      "notification": {
        "badge" :
        {
          "setNum" : 99
        }
      }
    },
    "target": {
      "token": ["MAMzLg**********lPW"]
    },
    "pushOptions": {
      "testMessage": true
    }
  }
  ```
  - **[projectId]**: project ID. To obtain the value, sign in to [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html), click **Development and services**, click the desired project, and go to **Project settings**.
  - **Authorization**: a character string in JWT format. Obtain the value by referring to [Authorization](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/push-scenariozed-api-request-struct#request-header).
  - **push-type**: The value **0** indicates the badge update message type.
  - **setNum**: badge number to be displayed on the app icon. The value is an integer in the range of [0, 100).
  - **token**: push token. Obtain the value by referring to [Obtaining a Push Token](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/push-get-token).
  - **testMessage** (optional): indicates whether a message is a test message. The value **true** indicates a test message. In each project, a maximum of 1000 test messages can be sent every day. Each push can carry up to 10 tokens. For details, please refer to [testMessage](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/push-scenariozed-api-request-param#pushoptions).
3. Verify that the device has received the badge update message by checking whether the badge number of the app has been updated to the expected value.

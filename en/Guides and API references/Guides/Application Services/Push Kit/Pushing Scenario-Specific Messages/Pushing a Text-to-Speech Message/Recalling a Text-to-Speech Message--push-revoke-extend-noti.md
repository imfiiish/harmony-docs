---
title: "Recalling a Text-to-Speech Message"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/push-revoke-extend-noti
fileName: push-revoke-extend-noti
lang: en
section: "Guides and API references > Guides > Application Services > Push Kit > Pushing Scenario-Specific Messages > Pushing a Text-to-Speech Message"
updated: "2026-12-02 11:49:32"
---
# Recalling a Text-to-Speech Message

#### Use Cases

If the content of a pushed text-to-speech message is incorrect or violates regulations, it may lead to negative consequences such as user complaints or penalties from regulatory authorities. Push Kit offers a message recall function to help reduce the negative effects in such scenarios.

- A push token and the **notifyId** field are required for message recalling.
- To use the message recall function, ensure that you have set the **notifyId** field when pushing text-to-speech messages.
- A message can be recalled only in the following scenarios:
  The message has not arrived at the device.
  The message has been displayed on the device but the user has not tapped it.

#### Constraints

The function of recalling text-to-speech messages supports phones, tablets, and PCs/2-in-1 devices. Starting from API version 5.1.0(18), support for wearables is added. From API version 6.1.0(23), TVs are also supported. From API version 26.0.1, cars are supported as well.

#### Development Procedure

1. Push a message by referring to [Sending a Text-to-Speech Message](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/push-send-extend-noti#development-procedure) and ensure that the app can receive the message properly.
2. Call the required REST API on your app server to recall the text-to-speech message. For details, please refer to [Message Revocation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/push-msg-revoke). The request example is as follows:
  ```
  // Request URL
  POST "https://push-api.cloud.huawei.com/v1/[clientId]/messages:revoke"
   
  // Request header
  Content-Type:application/json
  Authorization:Bearer eyJr*****OiIx---****.eyJh*****iJodHR--***.QRod*****4Gp---****
  push-type: 2
   
  // Request body
  {
    "notifyId": 1234567,
    "token": [
      "pushToken1",
      "pushToken2",
      "pushToken3"
    ]
  }
  ```

Use the V1 URL for the message recall API, and pass **clientId** as the path parameter. While other scenario-specific message push APIs use the V3 version with **projectId** in the path, this API uses **clientId** instead.

- [clientId]: Replace it with the client ID of your app. Refer to the relevant guide to obtain the ID.
- Authorization: a character string in JWT format. Obtain the value by referring to Authorization.
- push-type: The value 2 indicates the text-to-speech message type.
- notifyId: message ID, which uniquely identifies a message. For details, please refer to notifyId.
- token: push token. Obtain the value by referring to Obtaining a Push Token.

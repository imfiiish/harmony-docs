---
title: "Pushing Scenario-Specific Messages"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/push-scenes-send
fileName: push-scenes-send
lang: en
section: "Guides and API references > Guides > Application Services > Push Kit > Device-Cloud Debugging"
updated: "2026-12-02 11:48:56"
---
# Pushing Scenario-Specific Messages

#### Use Cases

Push Kit allows your app to connect to the cloud side using HTTPS, send scenario-specific messages using the V3 API for scenario-specific messaging, and define different values of **push-type** for different scenarios.

The following table lists the types of scenario-specific messages that you can send.

| push-type | Message Type |
| --- | --- |
| 0 | Alert message, including notification message and badge update message (Wearables and TVs do not support badge update messages.) |
| 1 | Widget update message |
| 2 | Text-to-speech message |
| 6 | Background message |
| 7 | Live view message (not supported by TVs, PCs/2-in-1 devices, and cars) |
| 10 | In-app call message (not supported by wearables, TVs, and PCs/2-in-1 devices) |
| 11 | MDM message (not supported by wearables, TVs, and cars) |

For details about scenario-specific messages, please refer to description of the REST API for [scenario-specific messaging](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/push-scenariozed-api-intro#use-cases).

#### Development Procedure

1. Send a request from your server to obtain a JWT. For details, please refer to [Generating a JWT Based on a Service Account](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/push-jwt-token).
2. Call the API provided by Push Kit on your app server to push scenario-specific messages. For details, please refer to description of the REST API for [scenario-specific messaging](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/push-scenariozed-api-intro#use-cases).
  **URL for calling the API using HTTPS POST:**
  ```
  POST "https://push-api.cloud.huawei.com/v3/[projectId]/messages:send"
  ```
  **[projectId]**: Replace it with your project ID. To obtain the project ID, sign in to [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html), click **Development and services**, click the desired project, and go to **Project settings**.
  **Request header example:**
  ```
  Content-Type: application/json
  Authorization: Bearer eyJr*****OiIx---****.eyJh*****iJodHR--***.QRod*****4Gp---****
  push-type: 0
  ```
  - The value of the Authorization parameter in the request header is the value Bearer combined with the JWT obtained in the previous step for generating a JWT from a service account online.
  - The push-type parameter in the request header indicates the scenario-specific message type. The value 0 indicates an alert message.
  **Message body example:**
  ```
  {
    "payload": {
      "notification": {
        "category": "MARKETING",
        "title": "Common notification title",
        "body": "Common notification content",
        "clickAction": {
          "actionType": 0
        },
        "notifyId": 12345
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
  - You can check more request examples for pushing scenario-specific messages.
  - You are advised to test functions before code development using a debugging tool, such as Postman.
3. (Optional) Receive the message receipt from Push Kit on your app server. For details, please refer to [Developing the Message Receipt](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/push-msg-receipt).

Push Kit provides Java-based server-side sample code for your reference (including obtaining a JWT and sending a notification message or widget update message). For details, please refer to the [sample code](https://gitcode.com/HarmonyOS_Samples/push-kit_-sample-code_-server-demo_-java).

#### Pushing a Notification Message Online in AppGallery Connect

**Currently, only alert messages support this function.**

1. Sign in to [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html), click **Development and services**, click the desired project, and go to **Project settings**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c6/v3/pmYNbMTZQTO5dluPkQ-zMQ/en-us_image_0000002800270540.png?HW-CC-KV=V1&HW-CC-Date=20261205T130504Z&HW-CC-Expire=31536000000&HW-CC-Sign=A390FB69114039495E1C22BC34BD0F3AFDEAEEDD759FCB0258D1744AF5CB1A64)
2. Find and click your project. Then go to **Grow** > **Push Kit** > **Notifications (V3 Beta)**. On this tab page displayed, click **Add notification** to create a push task.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/17/v3/d9W6_SozQbinvGzRn5IaQw/en-us_image_0000002800110606.png?HW-CC-KV=V1&HW-CC-Date=20261205T130504Z&HW-CC-Expire=31536000000&HW-CC-Sign=C14AE129B0DDA0B035E98949F9E09D02A085C6543D2B6946CDE1EA0B18091C9E)
3. Set task parameters. The following uses an alert message as an example.
  - **Configuring the push task**
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/50/v3/DapMrFhESRCs3l0C4tJe8g/en-us_image_0000002828550499.png?HW-CC-KV=V1&HW-CC-Date=20261205T130504Z&HW-CC-Expire=31536000000&HW-CC-Sign=B3673E3D1C872B0B7ECC993034B70DB18C2413EECE8FC8081927B864FA691BD7)
    | Parameter | Description |
    | --- | --- |
    | App | Target app for message push. This parameter is mandatory. |
    | Name | Name used to identify a notification in the console, which will not be displayed to users. This parameter is mandatory. |
    | Scenario | Scenario-specific message type. Currently, only the **ALERT** option is supported. |
  - **Configuring the push content - General parameters**
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4f/v3/XVADGbAsSCSNdefOdfLw2Q/en-us_image_0000002828670431.png?HW-CC-KV=V1&HW-CC-Date=20261205T130504Z&HW-CC-Expire=31536000000&HW-CC-Sign=C933EF304855444252CFC680D07A338A98E876ECD532A7A4EF62095D5ACC101C)
    | Parameter | Description |
    | --- | --- |
    | Test message (testMessage) | This parameter is mandatory and maps to the **testMessage** parameter in the corresponding scenario-specific message API. It indicates whether a message is a test message. The options are as follows: **false**: formal message **true** (default): test message |
    | Offline message cache mode (collapseKey) | This parameter is optional and maps to the **collapseKey** parameter in the corresponding scenario-specific message API. It specifies the offline message cache mode. The value ranges from -1 to 100. **-1** (default): All offline messages are cached. **0\–100**: offline message cache group ID. Offline messages are cached by group. In each group, only the latest offline message can be cached for each app. |
    | Message cache duration (ttl) | This parameter is optional and maps to the **ttl** parameter in the corresponding scenario-specific message API. It specifies the message cache duration, in seconds. When a user device is offline, the Push Kit server caches messages. If the user device goes online within the message cache duration, the messages are delivered. Otherwise, the messages are discarded. The default value is **86400** (1 day), and the maximum value is **1296000** (15 days). |
    | Batch task message ID (biTag) | This parameter is optional and maps to the **biTag** parameter in the corresponding scenario-specific message API. It indicates the tag of a message in a batch delivery task. The tag is returned to the app server when Push Kit sends the [message receipt](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/push-msg-receipt). The value contains a maximum of 64 bytes. |
    | Receipt ID (receiptId) | This parameter is optional and maps to the **receiptId** parameter in the corresponding scenario-specific message API. It specifies the receipt ID that associates with the receipt URL and configuration of the downlink message. For details about how to view the receipt ID, please refer to [Setting Receipt Parameters](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/push-msg-receipt#setting-receipt-parameters). |
  - **Configuring the push content - Sending messages to target devices**
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b7/v3/odnhwoJ8RpaRyNpKhrHPVg/en-us_image_0000002800270542.png?HW-CC-KV=V1&HW-CC-Date=20261205T130504Z&HW-CC-Expire=31536000000&HW-CC-Sign=43DF1AE47A39544E93A4B0D80C85545238D5685999B876947E24366951C50A28)
    | Parameter | Description |
    | --- | --- |
    | Device token (token) | This parameter is mandatory and maps to the **token** parameter in the corresponding scenario-specific message API. It specifies the tokens used to push messages to target users. **Example: MAMzL** |
  - **Configuring the push content - Content**
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0d/v3/EB-x2u4lS_uSu7ItlFtTHA/en-us_image_0000002800110608.png?HW-CC-KV=V1&HW-CC-Date=20261205T130504Z&HW-CC-Expire=31536000000&HW-CC-Sign=21679ACE3B334E7D74BF1F48FFAEA94A1783A8B4E37C2C61D42212E818E8E0EE)
    | Parameter | Description |
    | --- | --- |
    | Message type (category) | This parameter is mandatory and maps to the **category** parameter in the corresponding scenario-specific message API. It specifies the notification message type. After the [message self-classification permission](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/push-apply-right#message-self-classification) has been obtained, this parameter is used to identify the message type. Different notification message types will affect the message display and notification modes. The options are as follows: · **IM**: instant messaging · **VOIP**: voice/video call · **SUBSCRIPTION**: subscription · **TRAVEL**: travel · **HEALTH**: health · **WORK**: work reminder · **ACCOUNT**: account updates · **EXPRESS**: order & logistics · **FINANCE**: finance · **DEVICE_REMINDER**: device reminder · **MAIL**: email · **MARKETING**: news, content recommendation, social media feeds, product promotion, financial news, life news, survey, function recommendation, and operational activities (for content marking only; no message sending acceleration) · **PLAY_VOICE**: voice broadcast |
    | Title (title) | This parameter is mandatory and maps to the **title** parameter in the corresponding scenario-specific message API. It specifies the notification message title. |
    | Content (body) | This parameter is mandatory and maps to the **body** parameter in the corresponding scenario-specific message API. It specifies the notification message content. |
    | Action (actionType) | This parameter is mandatory and maps to the **actionType** parameter in **clickAction** in the corresponding scenario-specific message API. It specifies the action triggered by a message tap, which can be opening the app home screen or opening a custom page defined via **action** or **intentUri**. |
4. After the preceding steps are complete, click **Submit** in the upper right corner of the page to send the message.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/43/v3/Sc7RjLtlQYGOcRqCLwtE6g/en-us_image_0000002828550501.png?HW-CC-KV=V1&HW-CC-Date=20261205T130504Z&HW-CC-Expire=31536000000&HW-CC-Sign=6AD312705379BFAE76ABB997E8278CF86AD6D157243AD0F05CE68FBA5F7753A8)
  The preview effect is for reference only.

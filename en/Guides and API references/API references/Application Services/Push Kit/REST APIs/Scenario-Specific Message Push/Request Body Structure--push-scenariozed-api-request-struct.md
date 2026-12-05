---
title: "Request Body Structure"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/push-scenariozed-api-request-struct
fileName: push-scenariozed-api-request-struct
lang: en
section: "Guides and API references > API references > Application Services > Push Kit > REST APIs > Scenario-Specific Message Push"
updated: "2026-12-02 11:55:12"
---
# Request Body Structure

#### API Prototype

- **Protocol:** HTTPS POST
- **Direction:** Your server -> Huawei Push Kit server
- **URL:** https://push-api.cloud.huawei.com/v3/**[projectId]**/messages:send
- **Data format:** Content-Type: application/json

**[projectId]**: project ID. To obtain the value, sign in to [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html), click **Development and services**, click the desired project, and go to **Project settings**.

#### Request Header

| Parameter | Description | Example |
| --- | --- | --- |
| Authorization | Authentication mode: **JWT** **NOTE** HarmonyOS 5 and later versions no longer support OAuth 2.0-based authentication. For details, please refer to [Generating a JWT Based on a Service Account](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/push-jwt-token). **NOTE** You are advised to set the JWT validity period to 3600 seconds, within which a JWT can be reused. This parameter value is **Bearer** followed by a space character and then the obtained authentication information. | Bearer eyJr*****OiIx---****.eyJh*****iJodHR--***.QRod*****4Gp---**** |
| push-type | Message type. The options are as follows: **0**: alert message (notification message and badge message) **1**: widget update message **2**: text-to-speech message **6**: background message **7**: live view message **10**: in-app call message **11**: MDM message | 0 |

#### Request Body

| Parameter | Mandatory | Type | Description |
| --- | --- | --- | --- |
| payload | Yes | Object | Push message struct. Different **push-type** scenarios have different payload definitions. **0**: [AlertPayload](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/push-scenariozed-api-request-param#alertpayload-notification-message) (notification message) **0**: [BadgePayload](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/push-scenariozed-api-request-param#badgepayload-badge-update-message) (badge app icon update message) **1**: [FormUpdatePayload](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/push-scenariozed-api-request-param#formupdatepayload-widget-update-message) (widget update message) **2**: [ExtensionPayload](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/push-scenariozed-api-request-param#extensionpayload-text-to-speech-message) (text-to-speech message) **6**: [BackgroundPayload](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/push-scenariozed-api-request-param#backgroundpayload-background-message) (background message) **7**: [LiveViewPayload](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/push-scenariozed-api-request-param#liveviewpayload-live-view-message) (live view message) **10**: [VoIPCallPayload](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/push-scenariozed-api-request-param#voipcallpayload-in-app-call-message) (in-app call message) **11**: [MdmPayload](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/push-scenariozed-api-request-param#mdmpayload-mdm-message) (MDM message) |
| pushOptions | No | Object | Sending control parameter. For details, please refer to [pushOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/push-scenariozed-api-request-param#pushoptions). |
| target | Yes | Object | Sending target. For details, please refer to [target](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/push-scenariozed-api-request-param#target). |

```
Request Header
├── Content-Type: application/json
├── Authorization: API authentication token
└── push-type: Scenario-specific message type

Request Body
├── pushOptions
│    ├── testMessage: Indicates whether a message is a test message
│    └── Other parameters...
├── payload
│    # Type 1: Notification message. For details, please refer to AlertPayload.
│    └── notification
│         ├── category: Message type
│         ├── title: Notification title
│         ├── body: Notification body
│         └── Other parameters...
│
│    # Type 2: Widget update message. For details, please refer to FormUpdatePayload.
│    └── formUpdate
│         ├── formId: Instance ID of a service widget
│         ├── version: Version number of a widget update message
│         ├── images: Image data of a service widget
│         └── Other parameters...
│
│    # Type 3: Text-to-speech message. For details, please refer to ExtensionPayload.
│    ├── notification
│    │    ├── category: Message type
│    │    ├── title: Notification title
│    │    ├── body: Notification body
│    │    └── Other parameters...
│    └── extraData: Extension data
│
│    # Other types...
│
└── target
     └── token: Push Token
```

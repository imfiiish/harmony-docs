---
title: "Event APIs"
source: https://developer.huawei.com/consumer/en/doc/doccenter-celia/event-apis-0000001258039890
fileName: event-apis-0000001258039890
lang: en
section: "Development and testing > Celia > HUAWEI Ability Gallery > Supplementary Links"
updated: "2023-10-13 00:35:57"
---
# Event APIs

#### **1. Server URL**

[https://hag.hicloud.com/open-ability/v1](https://hag.hicloud.com/open-ability/v1)

#### **2. API for Sending an Ability Event Notification**

**API for Sending an Ability Event Notification**

#### **2.1 Basic Information**

Method: POST

URL: /service-events/notify

Note: A developer's server uses this API to send an ability event notification to a user.

#### **2.2 Request Header**

| Header Field | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| x-appid | App ID registered by a developer with HUAWEI Developer. | Yes | string | Regular expression pattern: [0-9]{1,20} |
| Authorization | App-level access token (AT), which must be prefixed with Bearer. | Yes | string | Regular expression pattern: [0-9]{1,20} |
| Content-Type | This field has a fixed value of application/json. | Yes | string | Regular expression pattern: [0-9]{1,20} |
| Accept | This field has a fixed value of application/json. | Yes | string | Regular expression pattern: [0-9]{1,20} |
| x-event-type | Event type. | Yes | string | Enumerated values are USER and COMMON. |

#### **2.3 Request Message**

Name: requestBody

Mandatory: Yes

Type: NotifyServiceEventsReq

Description: Request message.

#### **2.4****Response Message**

Result Code 200

Response body type: N/A

Description: An event notification request sent successfully. (HUAWEI Ability Gallery will asynchronously process the request. If an exception occurs during processing, HUAWEI Ability Gallery will discard the request.)

Result Code 400

Response body type: [ResultInfo](#section59911012145817)

Description: Parameter verification failed. The code is invalidParam.

Result Code 401

Response body type

Description: The gateway authentication result indicates that the app-level AT has expired or is invalid, and a new AT is needed.

Result Code 403

Response body type

Description: The gateway authentication result indicates that the developer does not have permission to call abilities provided by HUAWEI Ability Gallery.

Result Code 404

Response body type: [ResultInfo](#section59911012145817)

Description: The user does not exist. The code is userNotFound. This result code indicates that the user's account has been unbound in HUAWEI Ability Gallery. The developer's server should unbind the user's account, and stop sending event notifications to the user.

Result Code 429

Response body type: [ResultInfo](#section59911012145817)

Description: Traffic is limited because the number of client requests has exceeded the quota. The code is usageLimits. The client can try again using the exponential backoff strategy. The minimum retry interval is 30s.

Result Code 500

Response body type: [ResultInfo](#section59911012145817)

Description: Internal server error. The code is backendError. The client can try again using the exponential backoff strategy. The minimum retry interval is 1s.

Other Result Codes

Response body type

Description: Other errors. For result code 4*xx*, the client error must be located and resolved according to the error message.

For result code 5*xx*, the client can try again using the exponential backoff strategy. The minimum retry interval is 1s.

#### **3. API for Revoking an Ability Event Notification**

**API for Revoking an Ability Event Notification**

#### **3.1 Basic Information**

Method: POST

URL: /service-events/revoke

Note: A developer's server uses this API to revoke an ability event notification.

#### **3.2****Request Header**

| Header Field | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| x-appid | App ID registered by a developer with HUAWEI Developer. | Yes | string | Regular expression pattern: [0-9]{1,20} |
| Authorization | App-level AT, which must be prefixed with Bearer. | Yes | string | Regular expression pattern: [0-9]{1,20} |
| Content-Type | This field has a fixed value of application/json. | Yes | string | Regular expression pattern: [0-9]{1,20} |
| Accept | This field has a fixed value of application/json. | Yes | string | Regular expression pattern: [0-9]{1,20} |
| x-event-type | Event type. | Yes | string | Enumerated values are USER and COMMON. |

#### **3.3 Request Message**

Name: requestBody

Mandatory: Yes

Type: RevokeServiceEventsReq

Description: Request message.

#### **3.4 Response Message**

Result Code 200

Response body type: N/A

Description: A revoking request sent successfully. (HUAWEI Ability Gallery will asynchronously process the request. Therefore, this result code does not mean immediate revoking. If an exception occurs during processing, HUAWEI Ability Gallery will discard the request.)

Result Code 400

Response body type: [ResultInfo](#section59911012145817)

Description: Parameter verification failed. The code is **invalidParam**.

Result Code 401

Response body type

Description: The gateway authentication result indicates that the app-level AT has expired or is invalid, and a new AT is needed.

Result Code 403

Response body type

Description: The gateway authentication result indicates that the developer does not have permission to call abilities provided by HUAWEI Ability Gallery.

Result Code 404

Response body type: [ResultInfo](#section59911012145817)

Description: The user does not exist. The code is **userNotFound**. This result code indicates that the user's account has been unbound in HUAWEI Ability Gallery. The developer's server should unbind the user's account, and stop sending event notifications to the user.

Result Code 429

Response body type: [ResultInfo](#section59911012145817)

Description: Traffic is limited because the number of client requests has exceeded the quota. The code is usageLimits. The client can try again using the exponential backoff strategy. The minimum retry interval is 30s.

Result Code 500

Response body type: [ResultInfo](#section59911012145817)

Description: Internal server error. The code is backendError. The client can try again using the exponential backoff strategy. The minimum retry interval is 1s.

Other Result Codes

Response body type

Description: Other errors. For result code 4*xx*, the client error must be located and resolved according to the error message.

For result code 5*xx*, the client can try again using the exponential backoff strategy. The minimum retry interval is 1s.

#### **4. Basic Type Structure**

**Basic Type Structure**

#### **4.1 ResultCode**

Result type, which can be identified by the API caller in code.

| Type | Value Range |
| --- | --- |
| string | Enumerated values are invalidParam, tokenExpire, authFailed, userNotFound, usageLimits, and backendError. |

#### **4.2 ResultDesc**

Error details which can be used for reference during error locating.

If ResultCode is invalidParam, ResultDesc describes the incorrect parameter, for example, Parameter {} is invalid/should not be null/should be in [x,y].

If ResultCode is tokenExpire, ResultDesc describes the error, for example, User AccessToken Expired.

If ResultCode is authFailed, ResultDesc describes the restricted resource that is accessed, for example, Forbid notify message of other app.

If ResultCode is userNotFound, ResultDesc describes the error, for example, User not found.

If ResultCode is usageLimits, ResultDesc describes the restriction reason, for example, Request per minutes exceeds max limit.

If ResultCode is backendError, ResultDesc is set to Return Backend server error instead of an error description.

| Type | Value Range |
| --- | --- |
| string | / |

#### **5. Object Type Structure**

**Object Type Structure**

#### **5.1 NotifyServiceEventsReq**

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| requestTime | UTC time when a request is sent, in *yyyymmddhhmmssSSS* format. | Yes | string | Regular expression pattern: [0-9]{17} |
| requestId | Unique ID of an event, based on which a resent request or a message to be revoked can be identified. The server will reject resent requests. To enable the server to identify them, the client which supports request resending must ensure that the value of requestId in a resent request is the same as that in the original request. In other cases, the client must ensure that the value of requestId is unique in each message. It is recommended that this parameter be set to the UUID. | Yes | string | Regular expression pattern: [a-zA-Z0-9-]{1,64} |
| openId | ID assigned by Huawei to associate a third-party account with a HUAWEI ID. This parameter is mandatory for user events. | No | string | Maximum length: 512 characters |
| eventName | Event name defined by a developer, which is used to associate a card. | No | string | Maximum length: 100 characters |
| parameters | Event parameters defined by a developer, which are transparently transferred by HUAWEI Ability Gallery to the card. | No | string | Maximum length: 1024 characters |
| effectiveTime | UTC time when an event takes effect (such as hotel check-in time), in *yyyymmddhhmmssSSS* format. This parameter is mandatory when eventName is set. | No | string | Regular expression pattern: [0-9]{17} |
| expireTime | UTC time when an event expires, in *yyyymmddhhmmssSSS* format. After that time, users will not be notified of the event. This parameter is mandatory when eventName is set. | No | string | Regular expression pattern: [0-9]{17} |
| abilityId | Ability ID. | No | string | Maximum length: 128 characters |
| oAuthToken | Token information generated for a user according to OAuth specifications. | No | OAuthToken | / |
| overwriteByEventName | Indicates whether to overwrite other cards of the same ability subscribed to by the user, according to the event name. The default value is false. | No | boolean | / |
| overwriteByAbility | Indicates whether to overwrite other cards of the same ability subscribed to by the user. The default value is true. | No | boolean | / |
| content | The client reads this structure to obtain the templateContent parameter in Command returned from DDS, and sends the parameter value to the card. | No | ContentDef | / |

#### **5.2 OauthToken**

Token information generated for a user according to OAuth specifications.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| accessToken | AT | Yes | string | Minimum length: 512 characters |
| tokenExpire | Validity period of the AT in seconds. | Yes | long | Minimum value: 1. Maximum value: 3.16224E+7 |
| refreshToken | Refresh token (RT). | Yes | string | Minimum length: 512 characters |
| tokenType | Token type. The default value is **bearer**. | No | string | Minimum length: 64 characters |

#### **5.3 ContentDef**

The client reads this structure to obtain the templateContent parameter in Command returned from DDS, and sends the parameter value to the card.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| templateType | / | Yes | string | Minimum length: 1 character. Maximum length: 64 characters |
| items | Information about each category displayed on a card, such as the address and sports schedule. | No | ItemsDef[] | Maximum number of items: 100 |

#### **5.4 ItemsDef**

Template content definition. The content varies according to the type. For details, please refer to [Ability Category Schema Definition](https://developer.huawei.com/consumer/en/doc/distribution/service/ability-category-schema-0000001269764933).

Currently, this structure does not have any parameters.

#### **5.5 RevokeServiceEventsReq**

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| requestTime | UTC time when a request is sent, in *yyyymmddhhmmssSSS* format. | Yes | string | Regular expression pattern: [0-9]{17} |
| revokeBy | Revoke basis. The default value is REQUEST_ID. | No | string | Maximum length: 16 characters. Enumerated values are REQUEST_ID and EVENT_NAME. |
| requestId | Unique ID of an event, based on which a resent request or a message to be revoked can be identified. The server will reject resent requests. To enable the server to identify them, the client which supports request resending must ensure that the value of requestId in a resent request is the same as that in the original request. In other cases, the client must ensure that the value of requestId is unique in each message. It is recommended that this parameter be set to the UUID. This parameter is mandatory when revokeBy is set to REQUEST_ID. | No | string | Regular expression pattern: [a-zA-Z0-9-]{1,64} |
| eventName | Event name used to revoke an ability event notification. This parameter is mandatory when revokeBy is set to EVENT_NAME. | No | string | Maximum length: 100 characters |
| openId | ID assigned by Huawei to associate a third-party account with a HUAWEI ID. This parameter is mandatory for user events. | No | string | Maximum length: 512 characters |

#### **5.6 ResultInfo**

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| code | Result type, which can be identified by the API caller in code. | Yes | string(ResultCode) | / |
| desc | Error details which can be used for reference during error locating. If ResultCode is invalidParam, ResultDesc describes the incorrect parameter, for example, Parameter {} is invalid/should not be null/should be in [x,y]. If ResultCode is tokenExpire, ResultDesc describes the error, for example, User AccessToken Expired. If ResultCode is authFailed, ResultDesc describes the restricted resource that is accessed, for example, Forbid notify message of other app. If ResultCode is userNotFound, ResultDesc describes the error, for example, User not found. If ResultCode is usageLimits, ResultDesc describes the restriction reason, for example, Request per minutes exceeds max limit. If ResultCode is backendError, ResultDesc is set to Return Backend server error instead of an error description. | Yes | string(ResultDesc) | / |

---
title: "Account Binding APIs"
source: https://developer.huawei.com/consumer/en/doc/doccenter-celia/account-binding-apis-0000001257528078
fileName: account-binding-apis-0000001257528078
lang: en
section: "Development and testing > Celia > HUAWEI Ability Gallery > Supplementary Links"
updated: "2023-10-13 00:35:57"
---
# Account Binding APIs

#### **1. Server URL**

https://hag-sg.cloud.huawei.com/open-ability/v1

https://hag-eu.cloud.huawei.com/open-ability/v1

https://hag-ru.cloud.huawei.com/open-ability/v1

#### **2. API for Sending an Account Binding Result Notification**

**API for Sending an Account Binding Result Notification**

#### **2.1 Basic Information**

Method: POST

URL: /open-account-events/bind

Note: A developer's server uses this API to notify HUAWEI Ability Gallery of the result of an attempt to bind a Huawei user's OpenID or UID to a developer's account.

#### **2.2 Request Header**

| Header Field | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| x-appid | App ID registered by a developer with HUAWEI Developer. | Yes | string | Regular expression pattern: [0-9]{1,20} |
| Authorization | App-level access token (AT), which must be prefixed with **Bearer**. | Yes | string | Regular expression pattern: [0-9]{1,20} |
| Content-Type | This field has a fixed value of **application/json**. | Yes | string | Regular expression pattern: [0-9]{1,20} |
| Accept | This field has a fixed value of **application/json**. | Yes | string | Regular expression pattern: [0-9]{1,20} |

#### **2.3 Request Message**

Name: requestBody

Mandatory: Yes

Type: OpenAccountBindReq

Description: Request message.

#### **2.4 Response Message**

**Result Code 200**

Response body type: N/A

Description: Account binding successful.

**Result Code 400**

Response body type: ResultInfo

Description: Parameter verification failed. The code is **invalidParam**.

**Result Code 401**

Response body type: ResultInfo

Description: The gateway authentication result indicates that the app-level AT has expired or is invalid, and a new AT is needed.

**Result Code 403**

Response body type: ResultInfo

Description: The gateway authentication result indicates that the developer does not have permission to call abilities provided by HUAWEI Ability Gallery.

**Result Code 429**

Response body type: ResultInfo

Description: Traffic is limited because the number of client requests has exceeded the quota. The code is usageLimits. The client can try again using the exponential backoff strategy. The minimum retry interval is 30s.

**Result Code 500**

Response body type: ResultInfo

Description: Internal server error. The code is **backendError**. The client can try again using the exponential backoff strategy. The minimum retry interval is 1s.

**Other Result Codes**

Response body type: ResultInfo

Description: Other errors. For result code 4*xx*, the client error must be located and resolved according to the error message.

For result code 5*xx*, the client can try again using the exponential backoff strategy. The minimum retry interval is 1s.

#### **3. API for Sending an Account Unbinding Result Notification**

**API for Sending an Account Unbinding Result Notification**

#### **3.1 Basic Information**

Method: POST

URL: /open-account-events/unbind

Note：

A developer's server uses this API to notify HUAWEI Ability Gallery of the result of an attempt to unbind a Huawei user's OpenID or UID from a developer's account.

#### **3.2 Request Header**

| Header Field | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| x-appid | App ID registered by a developer with HUAWEI Developer. | Yes | string | Regular expression pattern: [0-9]{1,20} |
| Authorization | App-level access token (AT), which must be prefixed with **Bearer**. | Yes | string | Regular expression pattern: [0-9]{1,20} |
| Content-Type | This field has a fixed value of **application/json**. | Yes | string | Regular expression pattern: [0-9]{1,20} |
| Accept | This field has a fixed value of **application/json**. | Yes | string | Regular expression pattern: [0-9]{1,20} |

#### **3.3 Request Message**

Name: requestBody

Mandatory: Yes

Type: OpenAccountUnbindReq

Description: Request message.

#### **3.4 Response Message**

**Result Code 200**

Response body type: N/A

Description: Account unbinding successful. (This result code is also sent when the user's account is not bound.)

**Result Code 400**

Response body type: ResultInfo

Description: Parameter verification failed. The code is **invalidParam**.

**Result Code 401**

Response body type: ResultInfo

Description: The gateway authentication result indicates that the app-level AT has expired or is invalid, and a new AT is needed.

**Result Code 403**

Response body type: ResultInfo

Description: The gateway authentication result indicates that the developer does not have permission to call abilities provided by HUAWEI Ability Gallery.

**Result Code 429**

Response body type: ResultInfo

Description: Traffic is limited because the number of client requests has exceeded the quota. The code is **usageLimits**. The client can try again using the exponential backoff strategy. The minimum retry interval is 30s.

**Result Code 500**

Response body type: ResultInfo

Description: Internal server error. The code is **backendError**. The client can try again using the exponential backoff strategy. The minimum retry interval is 1s.

**Other Result Codes**

Response body type: ResultInfo

Description: Other errors. For result code 4*xx*, the client error must be located and resolved according to the error message.

For result code 5*xx*, the client can try again using the exponential backoff strategy. The minimum retry interval is 1s.

#### **4. Basic Type Structure**

**Basic Type Structure**

#### **4.1 ResultCode**

Result type, which can be identified by the API caller in code.

| Type | Value Range |
| --- | --- |
| string | Enumerated values are **invalidParam**,**tokenExpire**, **authFailed**, **userNotFound**, **usageLimits**, and **backendError**. |

#### **4.2 ResultDesc**

Error details which can be used for reference during error locating.

If **ResultCode** is **invalidParam**, **ResultDesc** describes the incorrect parameter, for example, **Parameter {} is invalid/should not be null/should be in [x,y]**.

If **ResultCode** is **tokenExpire**, **ResultDesc** describes the error, for example, **User AccessToken Expired**.

If **ResultCode** is **authFailed**, **ResultDesc** describes the restricted resource that is accessed, for example, **Forbid notify message of other app**.

If **ResultCode** is **userNotFound**, **ResultDesc** describes the error, for example, **User not found**.

If **ResultCode** is **usageLimits**, **ResultDesc** describes the restriction reason, for example, **Request per minutes exceeds max limit**.

If **ResultCode** is **backendError**, **ResultDesc** is set to **Return Backend server error** instead of an error description.

| Type | Value Range |
| --- | --- |
| string | / |

#### **5. Object Type Structure**

**Object Type Structure**

#### **5.1 OpenAccountBindReq**

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| requestTime | UTC time when a request is sent, in *yyyymmddhhmmssSSS* format. | Yes | string | Regular expression pattern: [0-9]{17} |
| openId | ID used to associate a developer's account with a Huawei user's account. | Yes | string | Maximum length: 512 characters |
| abilityId | Ability ID | No | string | Maximum length: 128 characters |

#### **5.2 OpenAccountUnbindReq**

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| requestTime | Time when an account binding request is sent, in *yyyymmddhhmmssSSS* format. This parameter is used to locate performance errors. | Yes | string | Regular expression pattern: [0-9]{17} |
| openId | ID used to associate a developer's account with a Huawei user's account. | Yes | string | Maximum length: 512 characters |

#### **5.3 ResultInfo**

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| code | Result type, which can be identified by the API caller in code. | Yes | string(ResultCode) | / |
| desc | Error details which can be used for reference during error locating. If **ResultCode** is **invalidParam**, **ResultDesc** describes the incorrect parameter, for example, **Parameter {} is invalid/should not be null/should be in [x,y]**. If **ResultCode** is**tokenExpire**, **ResultDesc** describes the error, for example, **User AccessToken Expired**. If **ResultCode**is **authFailed**, **ResultDesc** describes the restricted resource that is accessed, for example, **Forbid notify message of other app**. If **ResultCode**is **userNotFound**, **ResultDesc** describes the error, for example, **User not found**. If **ResultCode** is **usageLimits**, **ResultDesc** describes the restriction reason, for example, **Request per minutes exceeds max limit**. If **ResultCode** is **backendError**, **ResultDesc** is set to **Return Backend server error**instead of an error description. | Yes | string(ResultDesc) | / |

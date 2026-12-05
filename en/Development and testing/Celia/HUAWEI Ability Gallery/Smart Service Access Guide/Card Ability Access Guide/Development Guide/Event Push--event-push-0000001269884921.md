---
title: "Event Push"
source: https://developer.huawei.com/consumer/en/doc/doccenter-celia/event-push-0000001269884921
fileName: event-push-0000001269884921
lang: en
section: "Development and testing > Celia > HUAWEI Ability Gallery > Smart Service Access Guide > Card Ability Access Guide > Development Guide"
updated: "2023-10-13 00:35:57"
---
# Event Push

#### **Event Push Development**

After a user subscribes to a developer's ability on a Huawei product (such as HUAWEI Assistant), when the ability has a new feed, the developer's server pushes the feed to HUAWEI Ability Gallery as an event through the event notification API. When the user accesses the Huawei product, the event card is displayed. A typical application scenario is as follows: A user subscribes to the Ant Forest ability on HUAWEI Assistant. When the user's green energy changes, the developer's server pushes an event to HUAWEI Ability Gallery. When the user accesses HUAWEI Assistant, an event notification is displayed, indicating that the user's green energy in Ant Forest has changed.

The event push service process is applicable to card and content abilities in HUAWEI Ability Gallery.

The account binding and event push sample code please refer to [cpstub.en.](https://communityfile-drcn.op.hicloud.com/FileServer/getFile/cmtyManage/011/111/111/0000000000011111111.20200422110840.75684570666529678383563159167117:50511228005611:2800:D452ED8EB7A7ACDF957DABC3F23CEA954A95A1A9D625706129745C280ED616F8.zip?needInitFileName=true)

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162837.66779568853763230698003490022912:50001231000000:2800:EC653F6B292FA9A7E35408F42647459F15F1239E90EE243A5065B0556B1DBBD1.png?needInitFileName=true?needInitFileName=true)

1.Multiple functions are implemented, such as account binding check, user sign-in to a native or quick app with third-party accounts, and scheduled event card sending for unbound users.

The to-do part needs to be supplemented by you based on your own plans. To read the code, you need to understand the account binding process.

2.The project is implemented based on springcloud. The program entry is in the MyStub class.

3.External APIs are defined in the NewBindController class.

#### **1. Constraints**

(1) HUAWEI Ability Gallery checks the validity of each card triggered during event pushing. It will not store invalid cards, and will delete expired cards. For details about how to check the validity of a card, please refer to Event Card Validity Checking Rules.

(2) A maximum of five cards can be stored for each user of an ability. However, only one valid card whose trigger time is closest to the current time, is displayed on the Huawei product.

(3) If events to be pushed are closely associated with users, such as boarding reminders and selected stock information, accounts need to be bound before the events are pushed. For details, please refer to [Gaining Account Authorization from a Huawei User](https://developer.huawei.com/consumer/en/doc/distribution/service/account-binding-0000001225284868#section1558219116274).

#### **2. Processes**

Events to be pushed are classified into user events and common events, based on the relevance between events and users. User events, such as boarding reminders, green energy changes in Ant Forest, and taxi hiring in DiDi, need to be pushed to target users. Therefore, account binding is required. Common events, such as typhoon reminders, do not need to be differentiated for each user. Therefore, they can be pushed even without account binding.

**(1) Event notification for a card ability**

**Service process**

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162837.79130933298106472119895181082465:50001231000000:2800:88A3847808616DFE04FBE00D4C4118DCBC524688E8C7C096321044B228872E0B.png?needInitFileName=true?needInitFileName=true)

① A user subscribes to a third-party ability on a Huawei product, and then performs operations such as account authorization and sign-in to the developer's server (sign-in is not required to push common events).

② The developer's server obtains the permission to call the event notification API of HUAWEI Ability Gallery. For details, please refer to [Gaining Account Authorization from a Huawei User](https://developer.huawei.com/consumer/en/doc/distribution/service/account-binding-0000001269764937#section92721148192115) .

③ When the ability has a new feed, the developer's server calls the [event notification API](https://developer.huawei.com/consumer/en/doc/distribution/service/event-push-0000001225764760#section1742135174913) to send the feed to HUAWEI Ability Gallery as an event. The event message contains the event name (used to uniquely match a card), user's OpenID (obtained during account binding, which is optional for common events), and [card parameters](https://developer.huawei.com/consumer/en/doc/distribution/service/event-push-0000001225764760#section1488144112221)(used to obtain event details).

④ After receiving the event, HUAWEI Ability Gallery verifies the user identity (not required for common events) and card validity. Upon successful verification, HUAWEI Ability Gallery matches the event to a card based on the event name, and caches the card information (card template and card parameters).

⑤ The user accesses the Huawei product, triggering the product to request card information from HUAWEI Ability Gallery. After receiving the request, HUAWEI Ability Gallery checks for valid cards, and then returns the data of a valid card whose trigger time is closest to the current time.

⑥ The Huawei product loads the card, and the card uses the**onInit** method to obtain its parameters. If the developer's server has encapsulated the card content in the parameters during event pushing, the card is directly rendered and displayed. Otherwise, the card sends a request to the developer's server to obtain the card content for rendering and display.

⑦ The user views the new feed of the ability on the card. The user can also tap the card to open the third-party app (HTML5 app, quick app, or native app) and perform more operations as required.

**Development items**

① Develop an account binding API, which is required to push user events. For common events, this API is optional.

② Apply for an app ID on HUAWEI Developer, and obtain an app-level access token (AT).

③ Develop an event push API to push users' ability feeds to HUAWEI Ability Gallery as events.

④ Develop a card and an API for the card to interact with HUAWEI Ability Gallery.

**(2) Event notification for a content ability**

**Service process**

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162838.75676167352393469547945971905469:50001231000000:2800:74A5DAA68F30618D9E3A3B0483669D076C7D416D2528DC20CD513597554E2123.png?needInitFileName=true?needInitFileName=true)

① A user subscribes to a third-party ability on a Huawei product, and then performs operations such as account authorization and sign-in to the developer's server (sign-in is not required to push common events).

② The developer's server obtains the permission to call the event notification API of HUAWEI Ability Gallery. For details, please refer to [Gaining Account Authorization from a Huawei User](https://developer.huawei.com/consumer/en/doc/distribution/service/account-binding-0000001225284868#section1558219116274) .

③ When the ability has a new feed, the developer's server calls the [event notification API](https://developer.huawei.com/consumer/en/doc/distribution/service/event-push-0000001225764760#section1742135174913) to send the feed to HUAWEI Ability Gallery as an event. The event message contains the event name (used to uniquely match a card), user's OpenID (obtained during account binding, which is optional for common events), and [card parameters](https://developer.huawei.com/consumer/en/doc/distribution/service/event-push-0000001225764760#section1488144112221) (used to obtain event details).

④ After receiving the event, HUAWEI Ability Gallery verifies the user identity (not required for common events) and card validity. Upon successful verification, HUAWEI Ability Gallery matches the event to a card based on the event name, and caches the card information (card template and card parameters).

⑤ The user accesses the Huawei product, triggering the product to request card information from HUAWEI Ability Gallery. After receiving the request, HUAWEI Ability Gallery checks for valid cards, and then sends the data of a valid card whose trigger time is closest to the current time, to request the developer's server for event details.

⑥ After obtaining the event details, HUAWEI Ability Gallery encapsulates the card template and event details, and sends them to the Huawei product for card rendering and display.

⑦ The user views the new feed of the ability on the card. The user can also tap the card to open the third-party app (HTML5 app, quick app, or native app) and perform more operations as required.

**Development items**

① Develop an account binding API, which is required to push user events. For common events, this API is optional.

② Apply for an app ID on HUAWEI Developer, and obtain an app-level AT.

③ Develop an event push API to push users' ability feeds to HUAWEI Ability Gallery as events.

④ Develop an event details fulfillment API to return the detailed content to be displayed on the card.

**(3) Event notification revoking**

After an event card expires, HUAWEI Ability Gallery deletes related data. You do not need to pay attention to event notification revoking in this scenario.

#### **3. Event Card Validity Checking Rules**

- Formal state:

Event card effective time = Effective time in the event push request

Event card expiration time = MIN (Effective time in the event push request + Event stay duration configured in HUAWEI Ability Gallery, Expiration time in the event push request)

- Example:

Effective time in the event push request: 2020-04-15 10:00

Expiration time in the event push request: 2020-04-16 10:00

Stay duration configured in HUAWEI Ability Gallery: 48 hours

[2020-04-15 10:00, 2020-04-16 10:00]

Effective time in the event push request: 2020-04-15 10:00

Expiration time in the event push request: 2020-04-16 10:00

Stay duration configured in HUAWEI Ability Gallery: 12 hours

[2020-04-15 10:00, 2020-04-15 22:00]

- Test state:

Event card effective time = MAX (Server time when the event is received, Effective time in the event push request)

Event card expiration time = MIN (Server time when the event is received + Default stay duration (72 hours), Effective time in the event push request + Event stay duration (configured in HUAWEI Ability Gallery, 999 hours at most))

- Example:

Server time when the event is received: 2020-04-15 09:00

Effective time in the event push request: 2020-04-15 10:00

Expiration time in the event push request: 2020-04-17 10:00

Stay duration configured in HUAWEI Ability Gallery: 24 hours

Default stay duration: 72 hours

[2020-04-15 10:00, 2020-04-16 10:00]

Server time when the event is received: 2020-04-15 09:00

Effective time in the event push request: 2020-04-15 10:00

Expiration time in the event push request:2020-04-19 10:00

Stay duration configured in HUAWEI Ability Gallery: 80 hours

Default stay duration: 72 hours

[020-04-15 10:00, 2020-04-18 9:00]

- Note:

1. If the effective time in the event push request is later than the expiration time, the event is invalid.

2. If the expiration time in the event push request is earlier than the current server time, the event is invalid.

3. If the event card expiration time is earlier than the current server time, the card is invalid.

#### **Event APIs**

**Event APIs**

#### **1. Server URL**

China: https://hag.cloud.huawei.com/open-ability/v1

Europe: https://hag-eu.cloud.huawei.com/open-ability/v1

Asia Africa and Latin America: https://hag-sg.cloud.huawei.com/open-ability/v1

Russia: https://hag-ru.cloud.huawei.com/open-ability/v1

#### **2. API for Sending an Ability Event Notification**

**(1) Basic Information**

Method: POST

URL: /service-events/notify

Note: A developer's server uses this API to send an ability event notification to a user.

**(2) Request Header**

| Header Field | Description | Mandatory/Optional | Type | Value Range |
| --- | --- | --- | --- | --- |
| x-appid | App ID you have registered with HUAWEI Developers. | Mandatory | string | Regular expression pattern: [0-9]{1,20} |
| Authorization | App-level access token, which must be prefixed with **Bearer**. | Mandatory | string | Regular expression pattern: [0-9]{1,20} |
| Content-Type | This field has a fixed value of **application/json**. | Mandatory | string | Regular expression pattern: [0-9]{1,20} |
| Accept | This field has a fixed value of **application/json**. | Mandatory | string | Regular expression pattern: [0-9]{1,20} |
| x-event-type | Event Type | Mandatory | string | Enumerated values are **USER** and **COMMON**. |

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162838.62918766792121151202323641006691:50001231000000:2800:E1DEC5550F89280E89A13F9EC6D2918CC52525678F47CAB3A4B989EEEC2F3581.png?needInitFileName=true?needInitFileName=true)

To get App-level access token please refer to [Huawei OAuth APIs](https://developer.huawei.com/consumer/en/doc/distribution/service/account-binding-0000001225284868#section42861146173310).

**(3) Request Message**

Name: requestBody

Mandatory: Yes

Type: NotifyServiceEventsReq

Description: Request message.

**(4) Response Message**

Result Code 200

Response body type: N/A

Description: An event notification request sent successfully. (HUAWEI Ability Gallery will asynchronously process the request. If an exception occurs during processing, HUAWEI Ability Gallery will discard the request.)

Result Code 400

Response body type: [ResultInfo](#EN-US_TOPIC_0000001269884921__p25225575515)

Description: Parameter verification failed. The code is invalidParam.

Result Code 401

Response body type

Description: The gateway authentication result indicates that the app-level AT has expired or is invalid, and a new AT is needed.

Result Code 403

Response body type

Description: The gateway authentication result indicates that the developer does not have permission to call abilities provided by HUAWEI Ability Gallery.

Result Code 404

Response body type: [ResultInfo](#EN-US_TOPIC_0000001269884921__p25225575515)

Description: The user does not exist. The code is userNotFound. This result code indicates that the user's account has been unbound in HUAWEI Ability Gallery. The developer's server should unbind the user's account, and stop sending event notifications to the user.

Result Code 429

Response body type: [ResultInfo](#EN-US_TOPIC_0000001269884921__p25225575515)

Description: Traffic is limited because the number of client requests has exceeded the quota. The code is usageLimits. The client can try again using the exponential backoff strategy. The minimum retry interval is 30s.

Result Code 500

Response body type: [ResultInfo](#EN-US_TOPIC_0000001269884921__p25225575515)

Description: Internal server error. The code is backendError. The client can try again using the exponential backoff strategy. The minimum retry interval is 1s.

Other Result Codes

Response body type

Description: Other errors. For result code 4*xx*, the client error must be located and resolved according to the error message.

For result code 5*xx*, the client can try again using the exponential backoff strategy. The minimum retry interval is 1s.

#### **3. API for Notifying Non-Specified Users of an Ability Event**

**(1) Basic Information**

Method: POST

URL: /service-events/notify

Note: Your server uses this API to send an ability event notification.

**(2) Request Header**

| Header Field | Description | Mandatory/Optional | Type | Value Range |
| --- | --- | --- | --- | --- |
| x-appid | App ID you have registered with HUAWEI Developers. | M | string | Regular expression pattern: [0-9]{1,20} |
| Authorization | App-level access token, which must be prefixed with **Bearer**. | M | string | Regular expression pattern: [0-9]{1,20} |
| Content-Type | This field has a fixed value of **application/json**. | M | string | Regular expression pattern: [0-9]{1,20} |
| Accept | This field has a fixed value of **application/json**. | M | string | Regular expression pattern: [0-9]{1,20} |
| x-event-type | Event Type | M | string | The enumerated value is **COMMON**. The **openid** parameter is not carried. |

**Request Message**

Name: requestBody

Mandatory/Optional: mandatory

Type: NotifyServiceEventsReq

Description: Request message.

**Result Code 200**

Response body type: N/A

Description: An event notification request is sent successfully. (HUAWEI Ability Gallery will asynchronously process the request. If an exception occurs during processing, HUAWEI Ability Gallery will discard the request.)

**Result Code 400**

Response body type: [ResultInfo](#EN-US_TOPIC_0000001269884921__p25225575515)

Description: Parameter verification failed. The code is invalidParam.

**Result Code 401**

Response body type: N/A

Description: The gateway authentication result indicates that the app-level access token has expired or is invalid, and a new access token is needed.

**Result Code 403**

Response body type: N/A

Description: The gateway authentication result indicates that you do not have the permission to call abilities provided by HUAWEI Ability Gallery.

**Result Code 404**

Response body type: [ResultInfo](#EN-US_TOPIC_0000001269884921__p25225575515)

Description: The user does not exist. The code userNotFound is reported, indicating that the user's account has been unbound in HUAWEI Ability Gallery. Your server should unbind the user's account, and stop sending event notifications to the user.

**Result Code 429**

Response body type: [ResultInfo](#EN-US_TOPIC_0000001269884921__p25225575515)

Description: Traffic is limited because the number of client requests exceeds the quota. The code is usageLimits. The client can try again using the exponential backoff strategy. The minimum retry interval is 30s.

**Result Code 500**

Response body type: [ResultInfo](#EN-US_TOPIC_0000001269884921__p25225575515)

Description: Internal server error. The code is backendError. The client can try again using the exponential backoff strategy. The minimum retry interval is 1s.

**Result Code default**

Response body type: N/A

Description: Other errors. For result code 4*xx*, the client error must be located and resolved according to the error message.

For result code 5*xx*, the client can try again using the exponential backoff strategy. The minimum retry interval is 1s.

#### **4. API for Revoking an Ability Event Notification**

**(1) Basic Information**

Method: POST

URL: /service-events/revoke

Note: A developer's server uses this API to revoke an ability event notification.

**(2) Request Header**

| Header Field | Description | Mandatory/Optional | Type | Value Range |
| --- | --- | --- | --- | --- |
| x-appid | App ID you have registered with HUAWEI Developers. | Mandatory | string | Regular expression pattern: [0-9]{1,20} |
| Authorization | App-level access token, which must be prefixed with **Bearer**. | Mandatory | string | Regular expression pattern: [0-9]{1,20} |
| Content-Type | This field has a fixed value of **application/json**. | Mandatory | string | Regular expression pattern: [0-9]{1,20} |
| Accept | This field has a fixed value of **application/json**. | Mandatory | string | Regular expression pattern: [0-9]{1,20} |
| x-event-type | Event Type | Mandatory | string | Enumerated values are **USER** and **COMMON**. |

**(3) Request Message**

Name: requestBody

Mandatory: Yes

Type: RevokeServiceEventsReq

Description: Request message.

**(4) Response Message**

Result Code 200

Response body type: N/A

Description: A revoking request sent successfully. (HUAWEI Ability Gallery will asynchronously process the request. Therefore, this result code does not mean immediate revoking. If an exception occurs during processing, HUAWEI Ability Gallery will discard the request.)

Result Code 400

Response body type: [ResultInfo](#EN-US_TOPIC_0000001269884921__p25225575515)

Description: Parameter verification failed. The code is **invalidParam**.

Result Code 401

Response body type

Description: The gateway authentication result indicates that the app-level AT has expired or is invalid, and a new AT is needed.

Result Code 403

Response body type

Description: The gateway authentication result indicates that the developer does not have permission to call abilities provided by HUAWEI Ability Gallery.

Result Code 404

Response body type: [ResultInfo](#EN-US_TOPIC_0000001269884921__p25225575515)

Description: The user does not exist. The code is**userNotFound**. This result code indicates that the user's account has been unbound in HUAWEI Ability Gallery. The developer's server should unbind the user's account, and stop sending event notifications to the user.

Result Code 429

Response body type: [ResultInfo](#EN-US_TOPIC_0000001269884921__p25225575515)

Description: Traffic is limited because the number of client requests has exceeded the quota. The code is **usageLimits**. The client can try again using the exponential backoff strategy. The minimum retry interval is 30s.

Result Code 500

Response body type: [ResultInfo](#EN-US_TOPIC_0000001269884921__p25225575515)

Description: Internal server error. The code is **backendError**. The client can try again using the exponential backoff strategy. The minimum retry interval is 1s.

Other Result Codes

Response body type

Description: Other errors. For result code 4*xx*, the client error must be located and resolved according to the error message.

For result code 5*xx*, the client can try again using the exponential backoff strategy. The minimum retry interval is 1s.

#### **5. Basic Type Structure**

**(1) ResultCode**

Result type, which can be identified by the API caller in code.

| Type | Value Range |
| --- | --- |
| string | Enumerated values are **invalidParam**, **tokenExpire**, **authFailed**, **userNotFound**, **usageLimits**, and **backendError**. |

**(2) ResultDesc**

Error details which can be used for reference during error locating.

If ResultCode is invalidParam, ResultDesc describes the incorrect parameter, for example, Parameter {} is invalid/should not be null/should be in [x,y].

If ResultCode is tokenExpire, ResultDesc describes the error, for example, User AccessToken Expired.

If ResultCode is authFailed, ResultDesc describes the restricted resource that is accessed, for example, Forbid notify message of other app.

If ResultCode is userNotFound, ResultDesc describes the error, for example, User not found.

If ResultCode is usageLimits, ResultDesc describes the restriction reason, for example, Request per minutes exceeds max limit.

If ResultCode is backendError, ResultDesc is set to Return Backend server error instead of an error description.

| Type | Value Range |
| --- | --- |
| string | Enumerated values are**invalidParam**, **tokenExpire**, **authFailed**, **userNotFound**, **usageLimits**, and **backendError**. |

#### **6. Object Type Structure**

**(1) NotifyServiceEventsReq**

| Parameter | Description | Mandatory/Optional | Type | Value Range |
| --- | --- | --- | --- | --- |
| requestTime | UTC time when a request is sent, in *yyyyMMddhhmmssSSS* format. | Mandatory | string | Regular expression pattern: [0-9]{17} |
| requestId | Unique ID of an event, based on which a resent request or a message to be revoked can be identified. The server will reject repeated requests. To enable the server to identify a resent request, the client which supports request resending must ensure that the value of **requestId** in a resent request is the same as that in the original request. In other cases, the value of **requestId** is unique in each message. It is recommended that this parameter be set to a UUID. | Mandatory | string | Regular expression pattern: [a-zA-Z0-9-]{1,64} |
| openId | ID assigned by Huawei to associate user's ID in your app with the user's HUAWEI ID. This parameter is mandatory for user events. | Optional | string | Maximum length: 512 characters |
| eventName | Event name set by you, which is used to associate a card with an event. | Optional | string | Maximum length: 100 characters |
| parameters | Event parameters set by you, which are transparently transferred by HUAWEI Ability Gallery to the card. It is recommended that this parameter be set as a JSON object in string format. | Optional | string | Maximum length: 1024 characters |
| effectiveTime | Time when an event takes effect (such as hotel check-in time), in *yyyyMMddhhmmssSSS* format. This parameter is mandatory when **eventName**is set. The date when an event takes effect must be later than the date when the event notification is sent. | Optional | string | Regular expression pattern: [0-9]{17} |
| expireTime | Time when an event expires, in *yyyyMMddhhmmssSSS* format. After that time, users will not be notified of the event. This parameter is mandatory when **eventName** is set. | Optional | string | Regular expression pattern: [0-9]{17} |
| effectiveByUserTimeZone | Indicates whether **effectiveTime** and **expireTime** are set to a user's local time zone. By default, the original fulfillment is supported, and **effectiveTime** is set to the UTC time. The parameter **effectiveTime** is compulsory when **effectiveByUserTimeZone** is set to True. | Optional | boolean | / |
| abilityId | Ability ID. | Optional | string | Maximum length: 128 characters |
| oAuthToken | Token generated for a user by OAuth | Optional | [OAuthToken](#EN-US_TOPIC_0000001269884921__p15391444156) | / |
| overwriteByEventName | Indicates whether to overwrite other cards of the same ability the user has subscribed to according to the event name. The default value is **false**. | Optional | boolean | / |
| overwriteByAbility | Indicates whether to overwrite other cards of the same ability the user has subscribed to. The default value is **true**. | Optional | boolean | / |
| content | The client reads this field to obtain the **templateContent** parameter in **Command** returned by DDS, and sends the parameter value to the card. | Optional | [ContentDef](#EN-US_TOPIC_0000001269884921__p1963645771711) | / |

**(2) OauthToken**

Token information generated for a user according to OAuth specifications.

| Parameter | Description | Mandatory/Optional | Type | Value Range |
| --- | --- | --- | --- | --- |
| accessToken | AccessToken | Mandatory | string | Maximum length: 512 characters |
| tokenExpire | Validity period of the access token in seconds. | Mandatory | long | Minimum value: **1**. Maximum value: **3.16224E+7** |
| refreshToken | RefreshToken | Mandatory | string | Maximum length: 512 characters |
| tokenType | Token type. The default value is **bearer**. | Optional | string | Maximum length: 64 characters |

**(3) ContentDef**

The client reads this structure to obtain the templateContent parameter in Command returned from DDS, and sends the parameter value to the card.

| Parameter | Description | Mandatory/Optional | Type | Value Range |
| --- | --- | --- | --- | --- |
| templateType | / | Mandatory | string | Minimum length: 1 character. Maximum length: 64 characters |
| general CardInstance | General card template name. | Optional | string | Maximum length: 64 characters |
| items | Information about each category displayed on a card, such as the address and sports schedule. | Optional | [ItemsDef](#EN-US_TOPIC_0000001269884921__p77710312204) | Maximum number of items: 100 |
| buttonLinkArray | Card button information. | Optional | [ButtonInteraction](#EN-US_TOPIC_0000001269884921__p11362542171014) | / |

**(4) ItemsDef**

Template content definition. The content varies according to the type. For details, please refer to [Ability Category Schema Definition](https://developer.huawei.com/consumer/en/doc/distribution/service/ability-category-schema-0000001269764933#section18426142613510).

Currently, this structure does not have any parameters.

**(5) RevokeServiceEventsReq**

| Parameter | Description | Mandatory/Optional | Type | Value Range |
| --- | --- | --- | --- | --- |
| requestTime | UTC time when a request is sent, in *yyyyMMddhhmmssSSS* format. | Mandatory | string | Regular expression pattern: [0-9]{17} |
| revokeBy | Revoking basis. The default value is **REQUEST_ID**. | Optional | string | Maximum length: 16 characters. Enumerated values are **REQUEST_ID** and **EVENT_NAME**. |
| requestId | Unique ID of an event, based on which a resent request or a message to be revoked can be identified. The server will reject repeated requests. To enable the server to identify a resent request, the client which supports request resending must ensure that the value of **requestId** in a resent request is the same as that in the original request. In other cases, the value of**requestId** is unique in each message. It is recommended that this parameter be set to a UUID. This parameter is mandatory when **revokeBy** is set to **REQUEST_ID**. | Optional | string | Regular expression pattern: [a-zA-Z0-9-]{1,64} |
| eventName | Event name used to revoke an ability event notification. This parameter is mandatory when **revokeBy** is set to **EVENT_NAME**. | Optional | string | Maximum length: 100 characters |
| openId | ID assigned by Huawei to associate user's ID in your app with the user's HUAWEI ID. This parameter is mandatory for user events. | Optional | string | Maximum length: 512 characters |

**(6) ResultInfo**

| Parameter | Description | Mandatory/Optional | Type | Value Range |
| --- | --- | --- | --- | --- |
| code | Result type, which can be identified by the API caller in code. | Mandatory | string() | / |
| desc | Error details which can be used for reference during error locating. If **ResultCode** is **invalidParam**, **ResultDesc** describes the incorrect parameter, for example, **Parameter {} is invalid/should not be null/should be in [x,y]**. If **ReultCode** is **tokenExpire**, **ResultDesc** describes the error, for example, **User AccessToken Expired**. If **ResultCode** is **authFailed**, **ResultDesc** describes the restricted resource that is accessed, for example, **Forbid notify message of other app**. If **ResultCode** is **userNotFound**, **ResultDesc** describes the error, for example, **User not found**. If **ResultCode** is **usageLimits**, **ResultDesc** describes the restriction reason, for example, **Request per minutes exceeds max limit**. If **ResultCode** is **backendError**, **ResultDesc** is set to **Backend server error** instead of an error description. | Mandatory | string() | / |

**(7) ButtonInteraction**

| Parameter | Description | Mandatory/Optional | Type | Value Range |
| --- | --- | --- | --- | --- |
| webURL | HTML5 link to be redirected when a card is tapped. The value must be an HTTPS URL. | Optional | string | Maximum length: 512 characters |
| deepLink | Redirects to a native app. | Optional | [NativeAppLinkInteraction](#EN-US_TOPIC_0000001269884921__p116119414123) | / |
| quickApp | Redirects to a quick app. | Optional | [QuickAppLinkInteraction](https://developer.huawei.com/consumer/en/doc/distribution/service/account-binding-0000001269764937#EN-US_TOPIC_0000001269764937__p11574714141613) | / |
| buttonImageURL | Image URL corresponding to a hyperlink or button text, which is available when **buttonLinkArray** is set. The value must be an HTTPS URL. | Optional | string | Maximum length: 512 characters |
| buttonText | Text content of a hyperlink or button, which is available when **buttonLinkArray**is set. | Optional | string | Maximum length: 64 characters |

**(8) NativeAppLinkInteraction**

Redirects to a native app.

| Parameter | Description | Mandatory/Optional | Type | Value Range |
| --- | --- | --- | --- | --- |
| url | Deep link to an app. | Mandatory | string | Maximum length: 512 characters |
| appName | App name. | Mandatory | string | Maximum length: 256 characters |
| appPackage | App package name. | Mandatory | string | Maximum length: 256 characters |
| minVersion | Earliest version number of a native app. | Mandatory | long | / |
| minAndroidAPILevel | Minimum Android API level. | Mandatory | long | / |

**(9) QuickAppLinkInteraction**

Redirects to a quick app.

| Parameter | Description | Mandatory/Optional | Type | Value Range |
| --- | --- | --- | --- | --- |
| url | Deep link to a quick app. | Mandatory | string | Maximum length: 512 characters |
| minPlatformVersion | Minimum version of quick app engine. | Mandatory | long | / |
| minVersion | Earliest version number of a quick app. | Mandatory | long | / |

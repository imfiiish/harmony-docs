---
title: "Account Binding for Content Ability"
source: https://developer.huawei.com/consumer/en/doc/doccenter-celia/account-binding-0000001225444864
fileName: account-binding-0000001225444864
lang: en
section: "Development and testing > Celia > HUAWEI Ability Gallery > AI Lens Access Guide > Content Ability Access Guide > Development Guide"
updated: "2023-10-13 00:35:57"
---
# Account Binding for Content Ability

#### **1. Introduction**

**Introduction**

#### **1.1 What is Account Binding**

Account binding refers to the process of binding a user's HUAWEI ID and a developer's account, in order to implement access authorization between the two accounts. When a Huawei user attempts to enable a developer's ability that requires access authorization between the user and developer accounts, the Huawei device prompts the user to bind the account.

Account binding scenarios are as follows:

**1. Huawei authorizes developer**

In this scenario, a developer gains authorization to push event Notification to a Huawei user. For example, after an app account that provides the train ticket booking ability is authorized by a Huawei user, information about the train ticket booked by the user in the app is pushed to the user's HUAWEI ID. The information includes the train number, seat number, and departure time, and is displayed as a train ticket event reminder in an event reminder card in HUAWEI Assistant.

**2. Developer authorizes Huawei**

In this scenario, a Huawei user gains authorization to access a developer's server. For example, after an app account that provides the music ability authorizes a Huawei user, the user can use HiVoice to access and play content purchased in the app.

#### **1.2 When is Account Binding Required**

| Scenario | Require Account Binding | Ability Content Example |
| --- | --- | --- |
| A developer's ability provides content specific to the individual user. | Yes | A train ticket booking ability pushes ticket information to Huawei users who have made a booking. A music ability allows Huawei users to access their purchased content. |
| A developer's ability provides general content to all users | No | A sports event ability provides comprehensive sports event information, based on requests from HUAWEI Ability Gallery. A typhoon information ability pushes comprehensive notification related to typhoons. |

#### **1.3 Account Binding Development Process**

Account binding can be developed through the following three steps: selecting a binding scenario, determining the development content, and developing code.

**Figure 1-1** Development process

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162850.84121133010717170427467945863098:50001231000000:2800:EF583240D2C3E3C4AD1ECE948A2C807D32212E6FB6AD18249C4543F38A394E7C.png?needInitFileName=true?needInitFileName=true)

#### **1.4 Code Development References**

| Account Binding Scenario | Code Development Solution | Solution Description | Typical Ability Category | Development Guide Reference |
| --- | --- | --- | --- | --- |
| Huawei authorizes developer | Solution 1 | The Huawei user needs to sign in to the developer's account system, and the developer's server needs to record the binding relationship between the developer's account and user's openId. Then the developer's server can push event notifications to the user. | Food: Push order information. Stocks: Push individual stock performance. Taxis: Push taxi order information. Flights: Push flight information. Hotels: Push hotel order information. | [Binding an Account Through the HTML5, Native App, or Quick App Sign-In Page of a Developer](#section184693920574) [Unbinding Accounts Using a Quick App Card or an HTML5, Native App, or Quick App Sign-In Page](#section15148272313) |
| Solution 2 | The Huawei user does not need to sign in to the developer's account system, and instead can sign in directly to the developer's server, using their openId. The developer's server then can push event notifications to the user based on the openId. | Smart chat: Chat with the smart chatbot. | [Binding Accounts Using a HUAWEI ID](#section79161342131312) [Unbinding Accounts Using a Quick App Card or an HTML5, Native App, or Quick App Sign-In Page](#section15148272313) |  |
| Developer authorizes Huawei | Solution 3 | The Huawei user needs to sign in to the developer's account system. Then the developer's server needs to allocate an access token (AT) and refresh token (RT) to the user. The user will then be able to access authorized resources on the developer's server. | Audiobooks: Access purchased resources. | [Gaining Account Authorization from a Developer](#section18388146121215) |

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162850.54409589271074711351122598964388:50001231000000:2800:2146B2D224CFFF4D4DF1D46DB3E268FC31A3241B4AD12140F55A110D83D85995.png?needInitFileName=true?needInitFileName=true)

An openId is generated by Huawei, using an algorithm based on an app ID and a Huawei user ID. For details, please refer to Development Guide.

#### **2. Gaining Account Authorization from a Developer**

Huawei users can bind their account to a developer's to access resources such as audio album purchases on the developer's server.

#### **2.1 Constraints**

HUAWEI Ability Gallery uses authorization codes to access developer accounts, so these accounts must follow the OAuth2.0 protocol.

#### **2.2 Prerequisites**

The developer's account server follows the OAuth2.0 protocol.

The developer has an HTML5 authorization page where users can sign in.

#### **2.3 Binding Accounts**

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162850.38628888202777174393392032732633:50001231000000:2800:2E528AFC60190B0C3C69D7D7317761795868E178FFCDF051D34094C5031CF5CE.png?needInitFileName=true?needInitFileName=true)

1. In HUAWEI Ability Gallery, the developer defines an ability that authorizes the Huawei user to bind accounts.
2. The user taps the account binding button.
3. The Huawei device requests the developer's HTML5 authorization page. The developer sends the page URL to the Huawei device.
  Here's an example of an account authorization request:
  GET /authorize?response_type=code&client_id=s6BhdRkqt3&state=VU3f717ItF2Gu0Q2o2h9vIUfie8EqZDH &redirect_uri=https%3a%2f%2fhag.cloud.huawei.com%2faccount-link%2fv1%2fabilities%2fe2aa80c7b934484697c18b3c0d51af38 HTTP/1.1
  Content-Type: application/x-www-form-urlencoded
4. The Huawei device opens the page, and the user enters authorization credentials (such as username and password).
5. The developer's server verifies the credentials. If the information is correct, the developer's server allocates an authorization code to the user, and sets a redirection URL according to the redirect_uri parameter contained in the account request from the Huawei device.
  Here's an example of an account authorization response:
  HTTP/1.1 302 Found
  Location: [https://hag.cloud.huawei.com/account-link/v1/abilities/e2aa80c7b934484697c18b3c0d51af38?code=SplxlOBeZQQYbYS6WxSbIA&state=VU3f717ItF2Gu0Q2o2h9vIUfie8EqZDH](https://hag.cloud.huawei.com/account-link/v1/abilities/e2aa80c7b934484697c18b3c0d51af38?code=SplxlOBeZQQYbYS6WxSbIA&state=VU3f717ItF2Gu0Q2o2h9vIUfie8EqZDH)
6. Once it's received the HTTP result code 302, the Huawei device automatically redirects the user to HUAWEI Ability Gallery at the URL specified by Location.
7. HUAWEI Ability Gallery parses the authorization code.
8. HUAWEI Ability Gallery uses the authorization code to apply for an access token (AT) and refresh token (RT) from the developer's server.
  Here's an example of an AT request:
  POST /token HTTP/1.1
  Content-Type: application/x-www-form-urlencoded
  grant_type=authorization_code&code=SplxlOBeZQQYbYS6WxSbIA &redirect_uri=https%3a%2f%2fhag.cloud.huawei.com%2faccount-link%2fv1%2fabilities%2fe2aa80c7b934484697c18b3c0d51af38
  Here's an example of an AT response:
  ```
  HTTP/1.1 200 OK    
  Content-Type: application/json;charset=UTF-8    
  Cache-Control: no-store    
  Pragma: no-cache
   {      
  "access_token":"2YotnFZFEjr1zCsicMWpAA",      
  "token_type":"bearer",      
  "expires_in":3600,      
  "refresh_token":"tGzv3JOkF0XG5Qx2TlKWIA"
   }
  ```

9. HUAWEI Ability Gallery saves the mapping between the user's Huawei UID and the AT and RT allocated by the developer's server, and sends it to the Huawei device. The account is authorized successfully.

10. The user queries the ability on the Huawei device.

11. HUAWEI Ability Gallery queries the user's AT based on the Huawei UID.

12. HUAWEI Ability Gallery sends the AT to the developer's server, and the developer's server uses it to authenticate the user.

#### **2.4 Refreshing an AT**

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162850.74981721430521431326000253076479:50001231000000:2800:7644A03AFB3EE543D4EA23D6B86B7E4DCC12C463D7EFD4D0A9366F9E2E760773.png?needInitFileName=true?needInitFileName=true)

1. If HUAWEI Ability Gallery detects that a user's AT has expired, it will use the RT to apply for a new AT from the developer's server.

Here's an example of an AT refresh request:

```
POST /token HTTP/1.1         
Content-Type: application/x-www-form-urlencoded
grant_type=refresh_token&refresh_token=tGzv3JOkF0XG5Qx2TlKWIA
```

Note: The developer must ensure that the URL for refreshing the AT is the same as that for requesting the AT.

Here's an example of an AT refresh response:

```
HTTP/1.1 200 OK    
Content-Type: application/json;charset=UTF-8    
Cache-Control: no-store    
Pragma: no-cache
 {      
"access_token":"2YotnFZFEjr1zCsicMWpAA",      
"token_type":"bearer",      
"expires_in":3600,      
"refresh_token":"tGzv3JOkF0XG5Qx2TlKWIA"
 }
```

2. HUAWEI Ability Gallery refreshes the mapping between the user's Huawei UID and the AT and RT allocated by the developer's server.

#### **3. Gaining Account Authorization from a Huawei User**

The account binding and event push sample code please refer to [cpstub.en.](https://communityfile-drcn.op.hicloud.com/FileServer/getFile/cmtyManage/011/111/111/0000000000011111111.20200422111121.67911645143517335987608897915521:50520205033542:2800:037C3042F41FF2DBB6828B8F9CA2D3D8DAC073ED0496F9ECD7FDBE9E531FB8BB.zip?needInitFileName=true)

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162850.29169609523883887104387736411607:50001231000000:2800:FE26B4A0EC544648AB3AF91E09055878FC77CBACEA04BCD708CF5DF74E6DB814.png?needInitFileName=true?needInitFileName=true)

1.Multiple functions are implemented, such as account binding check, user sign-in to a native or quick app with third-party accounts, and scheduled event card sending for unbound users.

The to-do part needs to be supplemented by you based on your own plans. To read the code, you need to understand the account binding process.

2.The project is implemented based on springcloud. The program entry is in the MyStub class.

3.External APIs are defined in the NewBindController class.

Developers can bind their accounts to HUAWEI IDs so they can push event notifications to Huawei users.

**Scenario**

Developers can bind their accounts to HUAWEI IDs so they can push event notifications to Huawei users. A developer account can be bound to only one HUAWEI ID. If a developer account that has been bound needs to be bound to another HUAWEI ID, the developer needs to call the account unbinding notification API to notify Huawei of the unbinding and then update the account binding relationship in the developer's database. For example, when the current database of a developer has recorded {cpUid,hwopenId1} and HUAWEI Ability Gallery synchronizes hwopenId2 to the developer, the developer needs to call the account unbinding notification API to instruct HUAWEI Ability Gallery to delete the binding relationship of hwopenId1 and change the record to {cpUid,hwopenId2}.

#### **3.1 Constraints**

A unique OpenID is generated each time a HUAWEI ID applies to a new app. When applying to the same app, the same OpenID will always be generated.

#### **3.2 Prerequisites**

1. An app ID has been applied for on HUAWEI Developer, or an existing app ID is available.

2. Either of the following is true:

(1) The developer has provided an HTML5, native app, or quick app sign-in page.

(2) The developer has obtained the Huawei user's OpenID.

#### **3.3 Binding an Account Through the HTML5, Native App, or Quick App Sign-In Page of a Developer**

**(1) Application Scenario**

The developer provides an HTML5, native app, or quick app sign-in page. The developer also needs to bind their account to the user's HUAWEI ID.

**(2) Implementation Process**

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162850.89215588826004863589413843742310:50001231000000:2800:E8A4987D42822C04CF1404E1AF9D5B42D9E075D48A0F5A71529B71D317D0BF9D.png?needInitFileName=true?needInitFileName=true)

① The Huawei user enables an ability in HUAWEI Assistant on a Huawei device.

② HUAWEI Assistant determines that the ability requires account binding, and uses the developer's app ID to obtain the user's OpenID on behalf of the developer.

③ The Huawei device synchronizes the account authorization information, including the user's OpenID, to HUAWEI Ability Gallery.

④ Once HUAWEI Ability Gallery has determined that the developer is using a customized sign-in mode, it will find the URL defined by the developer, which is used to receive the instruction to synchronize account authorization information.

⑤ HUAWEI Ability Gallery calls the developer's API to synchronize account authorization information to the developer's server. For details, please refer to [[INF14] API for Synchronizing Account Authorization Information](#EN-US_TOPIC_0000001225444864__p1848391515346). The developer's server concatenates the user's OpenID to the URL of the HTML5 sign-in page, deep link to the native app sign-in page, or deep link to the quick app sign-in page, and sends the address to the HuawⅠei device through HUAWEI Ability Gallery.

Ⅰ Here's an example of an HTML5 sign-in page: https://hag.huawei.com/hagLogin.html?openId=xxxx

Ⅱ Here's an example of a native app sign-in page: hwapp://com.huawei.hag/openId=xxxx

Ⅲ Here's an example of a quick app sign-in page: hwfastapp://com.huawei.hag/openId=xxxx

⑥ The Huawei device opens the sign-in page.

⑦ The user enters the authorization credentials (such as the username and password) on the sign-in page.

⑧ The sign-in page submits the credentials and OpenID to the developer's server.

⑨ Once the developer's server has verified the credentials, it will bind the developer's account to the user's OpenID.

⑩ The developer's server sends the account binding result to HUAWEI Ability Gallery through an API. For details, please refer to [INF5] API for Obtaining an App-Level AT and [[INF6] API for Sending an Account Binding Result Notification](https://developer.huawei.com/consumer/en/doc/distribution/service/account-binding-apis-0000001257528078#section545111243379).

⑪ The Huawei device queries the account binding status of the user in HUAWEI Ability Gallery and changes the local user status to bound.

Note: If the server wants to know which user's card is accessing the server, a token needs to be allocated as an event parameter when the event is pushed (the token is allocated in the "parameters" field in Event Notification API. For details about the API, see the [Event APIs](https://developer.huawei.com/consumer/en/doc/distribution/service/event-apis-0000001258039890#section4661726171513), when accessing the server, the card uses the token as a unique user. The server reads user information based on the token to identify the user. In this scenario, you need to ensure that the validity period of the token is the same as the validity period of the event.

#### **3.4 Binding Accounts Using a HUAWEI ID**

**(1) Application Scenario**

① The developer does not have their own account system.

② The developer does not require Huawei users to sign in to their own account.

Generally, a developer only requires a Huawei user's OpenID to implement account binding.

**(2) Implementation Process**

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162850.84235148855385447584368232792354:50001231000000:2800:BA56325A405A9A1F4BFA88A25B2223C81E0F45F5C98258A4CD594123D03F39E8.png?needInitFileName=true?needInitFileName=true)

① The Huawei user enables an ability in HUAWEI Assistant on a Huawei device.

② HUAWEI Assistant determines that the ability requires account binding, and uses the developer's app ID to obtain the user's OpenID on behalf of the developer.

③ The Huawei device synchronizes the account authorization information, including the user's OpenID, to HUAWEI Ability Gallery.

④ Once HUAWEI Ability Gallery has determined that the developer is using a customized sign-in mode, it will find the URL defined by the developer, which is used to receive the instruction to synchronize account authorization information.

⑤ HUAWEI Ability Gallery calls the developer's API to synchronize account authorization information to the developer's server. For details, please refer to [[INF14] API for Synchronizing Account Authorization Information](#EN-US_TOPIC_0000001225444864__p1848391515346).

⑥ The developer's server records the user's OpenID, and the binding is complete.

⑦ The developer's server sends the account binding result to HUAWEI Ability Gallery through an API. For details, please refer to [INF5] API for Obtaining an App-Level AT and [[INF6] API for Sending an Account Binding Result Notification](#section554514211246).

⑧ The Huawei device queries the account binding status of the user in HUAWEI Ability Gallery and changes the local user status to bound.

#### **3.5 Unbinding Accounts Using a Quick App Card or an HTML5, Native App, or Quick App Sign-In Page**

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162850.03261816362680523763831412785166:50001231000000:2800:9FA8347217CA81D234194508A507ADD3C6E8FC9824AF0CE70E894D0C4D3333EC.png?needInitFileName=true?needInitFileName=true)

(1) The Huawei user whose account has been bound to a developer's account signs in to HUAWEI Assistant on a Huawei device and opens the ability setting page.

(2) The user taps the account unbinding button.

(3) HUAWEI Assistant uses the developer's app ID to obtain the user's OpenID on behalf of the developer.

(4) The Huawei device synchronizes the account authorization cancellation information, including the user's OpenID, to HUAWEI Ability Gallery.

(5) HUAWEI Ability Gallery calls the developer's API to synchronize account authorization cancellation information to the developer's server. For details, please refer to [[INF15] API for Synchronizing Account Authorization Cancellation Information](#EN-US_TOPIC_0000001225444864__p208262139392).

(6) The developer's server unbinds the accounts and sends the account unbinding result to HUAWEI Ability Gallery through an API. For details, please refer to [[INF7] API for Sending an Account Unbinding Notification](https://developer.huawei.com/consumer/en/doc/distribution/service/account-binding-apis-0000001257528078#section1081020111808).

(7) The Huawei device queries the account binding status of the user in HUAWEI Ability Gallery and changes the local user status to unbound.

#### **3.6 Appendix**

**(1) [INF14] API for Synchronizing Account Authorization Information**

**API Description**

This API is used to send the OpenID of a Huawei user to a developer's server. The developer's server will then send the URL of an HTML5 sign-in page, deep link to a native app sign-in page, or deep link to a quick app sign-in page, so it can bind the developer's account to the Huawei user's.

**Server URL**

https://your.fulfillment.hostname/your/base/path

**Ability Fulfillment API**

**Basic Information**

Method: POST

URL: /your/account/directive/path/

Note: Call the URL that you entered in HUAWEI Ability Gallery to receive instructions for synchronizing account authorization information.

**Request Header**

| Header Field | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| accessKey | Access key entered by a developer in HUAWEI Ability Gallery to synchronize account authorization information. | Yes | string | Maximum length: 64 characters |
| sign | Parameter signature: Base64(HMAC-SHA256(secretKey, ts)). In the signature, secretKey indicates the secret access key entered by a developer in HUAWEI Ability Gallery to synchronize account authorization information. | Yes | string | Maximum length: 256 characters |
| ts | Timestamp, which is used for encryption and cache penetration. The value is the number of milliseconds between the current computer time and 00:00:00 on January 1, 1970 (GMT). | Yes | string | Maximum length: 16 characters |

**Request Message**

Name: requestBody

Mandatory: Yes

Type: AccountDirectiveReqBody

Description: Request message body.

Example:

```
{
"version": "1.0",
"header": {
 "type": "Directive",
 "timestamp": "15869741258",
 "name": "AcceptGrant",
 "namespace": "Authorization"
 },
"inquire": {
"inquireId": "efd1f6ca-8fdf-11e8-9eb6-529269fb1459",
 "payload": {
 "grant": {
  "type": "OAuth2.Authorization",
  "openId": "ZU5uc3v045B6gkNSIXmf0414BQJQ5O37",
"sign": "TZ5uc3v0BQJQ5SIXmf0414O3745B6gkNXYZQPR",
"abilityId": "7a0af511a91f4591b4efbbaacd8bee60"
 }
 }
 }
}
```

Note: sign=Base64(HMAC-SHA256(openId, ts))

**Response Message**

**Result Code 200**

Response body type: AccountDirectiveRspBody

Description: The ability fulfillment is complete and the processing result is sent back.

Example:

```
{
"version": "1.0",
"reply": {
"accountLoginAddr": {
 "webURL": "https://hag.huawei.com/hagLogin.html?openId=xxxx"
 }
 },
 "errorCode": "0",
 "errorMessage": "ok"
}
```

**Result Code 400**

Response body type: AccountDirectiveRspBody

Description: Parameter verification failed.

**Result Code 500**

Response body type: AccountDirectiveRspBody

Description: Internal server error.

**(2) [INF15] API for Synchronizing Account Authorization Cancellation Information**

**API Description**

This API is used to communicate a Huawei user's OpenID to a developer's server so that the OpenID can be used to unbind the two accounts.

**Server URL**

https://your.fulfillment.hostname/your/base/path

**Ability Fulfillment API**

**Basic Information**

Method: POST

URL: /your/account/directive/path/

Note: Call the URL that you entered in HUAWEI Ability Gallery to receive instructions for synchronizing account authorization information.

**Request Header**

| Header Field | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| accessKey | Access key entered by a developer in HUAWEI Ability Gallery to synchronize account authorization information. | Yes | string | Maximum length: 64 characters |
| sign | Parameter signature: Base64(HMAC-SHA256(secretKey, ts)). In the signature, secretKey indicates the secret access key entered by a developer in HUAWEI Ability Gallery to synchronize account authorization information. | Yes | string | Maximum length: 256 characters |
| ts | Timestamp, which is used for encryption and cache penetration. The value is the number of milliseconds between the current computer time and 00:00:00 on January 1, 1970 (GMT). | Yes | string | Maximum length: 16 characters |

**Request Message**

Name: requestBody

Mandatory: Yes

Type: AccountDirectiveReqBody

Description: Request message body.

Example:

```
{
"version": "1.0",
"header": {
 "type": "Directive",
 "timestamp": "15869741258",
 "name": "AcceptGrant",
 "namespace": "Deauthorization"
 },
"inquire": {
"inquireId": "efd1f6ca-8fdf-11e8-9eb6-529269fb1459",
 "payload": {
 "grant": {
  "type": "OAuth2.Authorization",
  "openId": "ZU5uc3v045B6gkNSIXmf0414BQJQ5O37",
"sign": "TZ5uc3v0BQJQ5SIXmf0414O3745B6gkNXYZQPR",
"abilityId": "7a0af511a91f4591b4efbbaacd8bee60"
 }
 }
 }
}
```

Note: sign=Base64(HMAC-SHA256(openId, ts))

**Response Message**

**Result Code 200**

Response body type: AccountDirectiveRspBody

Description: The ability fulfillment is complete and the processing result is sent back.

Example:

```
{
"version": "1.0",
"reply": {
 },
 "errorCode": "0",
 "errorMessage": "ok"
}
```

**Result Code 400**

Response body type: AccountDirectiveRspBody

Description: Parameter verification failed.

**Result Code 500**

Response body type: AccountDirectiveRspBody

Description: Internal server error.

**Result Code Definition**

| HTTP Result Code | Service Result Code | Result Message |
| --- | --- | --- |
| 200 | 0 | OK |
| 400 | 1 | Invalid parameter |
| 400 | 2 | Incorrect signature |
| 400 | 3 | Too many parameters |
| 400 | 4 | Unsupported signature method |
| 400 | 5 | Invalid/Used timestamp parameter |
| 400 | 6 | Unsupported open api |
| 401 | 12 | Session key invalid or no longer valid |
| 403 | 31 | Forbidden |
| 400 | 32 | Data parse error |
| 400 | 80 | Request Timeout |
| 500 | 101 | Unknown error |
| 500 | 102 | Server internal error |
| 500 | 103 | Service temporarily unavailable |

**(3) Object Type Structure**

**AccountDirectiveReqBody**

In the request message body, the type of the **inquire** structure is determined according to **header.type**. Currently, two types are available: account authorization information synchronization and account authorization cancellation information synchronization.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| version | Requested version number. | Yes | string | Maximum length: 16 characters Default value: 1.0 |
| header | Request header. | Yes | Header | / |
| inquire | Request content. | Yes | DirectiveRequest | / |

**Header**

Request header.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| type | Type of the **inquiry** structure in the request body. This parameter has a fixed value of **Directive**. | Yes | string | Maximum length: 64 characters |
| timestamp | Request timestamp in seconds. The value is a digital string. You can use **System.currentTimeMillis()*1000** to obtain the value. | No | string | Maximum length: 64 characters |
| name | This parameter has a fixed value of **AcceptGrant**. | Yes | string | Maximum length: 64 characters |
| namespace | In the API for synchronizing account authorization information, this parameter is set to **Authorization**. In the API for synchronizing account authorization cancellation information, this parameter is set to **Deauthorization**. | Yes | string | Maximum length: 64 characters |

**DirectiveRequest**

Request content.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| inquireId | Unique ID of a request. | Yes | String | Maximum length: 128 characters |
| payload | Actual content of the request body. | Yes | AccountLinkPayload | / |

**AccountLinkPayload**

Request content.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| grant | Account authorization information about a user. | Yes | AccountLinkGrant | / |

**AccountLinkGrant**

Request content.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| type | Account authorization information type. Currently, this parameter has a fixed value of **OAuth2.Authorization**. | Yes | String | Maximum length: 64 characters |
| openId | OpenID of a Huawei user. | Yes | String | Maximum length: 512 characters |

**AccountDirectiveRspBody**

Response body.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| version | Requested version number. | Yes | string | Maximum length: 16 characters Default value: 1.0 |
| reply | Query result. | Yes | Reply | / |
| errorCode | Result code. | Yes | string | Maximum length: 32 characters |
| errorMessage | Result message. | / | / | / |

**Reply**

Response sent by a developer's server.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| accountLoginAddr | Sign-in page sent by a developer's server, which can be an HTML5, native app, or quick app sign-in page. | No | AccountDirectiveInteraction | / |

**AccountDirectiveInteraction**

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| webURL | HTTPS URL of an HTML5 sign-in page. | No | string | Maximum length: 512 characters |
| deepLink | Information about a native app sign-in page. | No | NativeAppLinkInteraction | / |
| quickApp | Information about a quick app sign-in page. | No | QuickAppLinkInteraction | / |

**NativeAppLinkInteraction**

Information about a native app sign-in page.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| url | Deep link to the native app. | Yes | string | Maximum length: 512 characters |
| appName | App name. | No | string | Maximum length: 256 characters |
| appPackage | App package name. | Yes | string | Maximum length: 256 characters |
| minVersion | Earliest version number of the native app. | Yes | long | / |
| minAndroidAPILevel | Minimum Android API level. | No | long | / |

**QuickAppLinkInteraction**

Information about a quick app sign-in page.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| url | Deep link to the quick app. | Yes | string | Maximum length: 512 characters |
| minPlatformVersion | Earliest version number of the quick app engine. | Yes | long | / |
| minVersion | Earliest version number of the quick app. | Yes | long | / |

#### **4. Huawei OAuth APIs**

**Huawei OAuth APIs**

#### **4.1 API for Obtaining an App-Level AT**

**(1) API Description**

When a developer's server accesses HUAWEI Ability Gallery, an app-level AT is required for authentication. This API is used by the developer's server to apply to the Huawei authentication server for an app-level AT.

**(2) API URL**

| Item | Description |
| --- | --- |
| Message direction | Developer's server > Huawei authentication server |
| Method | HTTPS + POST |
| URL in the production environment | https://login.cloud.huawei.com/oauth2/v2/token |

**(3) Request Message**

Request header

| Key | Value | Remarks |
| --- | --- | --- |
| Content-Type | application/x-www-form-urlencoded | / |

Request body

| Key | Type | Value | Remarks |
| --- | --- | --- | --- |
| grant_type | string | client_credentials | This key has a fixed value. |
| client_id | string | Developer's app ID | / |
| client_secret | string | Developer's app secret | / |

These keys and values are concatenated into the request body, which is a character string in the following format: "key1=" + urlEncode(value1) + "&key2=" + urlEncode(value2) + ...

The value of each key must be encoded in urlEncode mode.

**(4) Response Message**

① If there are no errors in the request, the Huawei authentication server will send a JSON string consisting of the following parameters.

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| access_token | string | Yes | AT. |
| expires_in | int | Yes | Validity period of the AT in seconds. The default value is 60 seconds. |
| scope | string | No | Access scope of the AT. |

② If there are errors in the request, the Huawei authentication server will send a JSON string consisting of the following parameters.

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| error | string | Yes | Error code. |
| error_description | string | Yes | Error description. |

#### **5. Account Binding APIs**

**Account Binding APIs**

#### **5.1 Server URL**

China: https://hag.cloud.huawei.com/open-ability/v1

Europe: https://hag-eu.cloud.huawei.com/open-ability/v1

Asia Africa and Latin America: https://hag-sg.cloud.huawei.com/open-ability/v1

Russia: https://hag-ru.cloud.huawei.com/open-ability/v1

#### **5.2 API for Sending an Account Binding Result Notification**

**(1) Basic Information**

Method: POST

URL: /open-account-events/bind

Note: A developer's server uses this API to notify HUAWEI Ability Gallery of the result of an attempt to bind a Huawei user's OpenID or UID to a developer's account.

**(2) Request Header**

| Header Field | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| x-appid | App ID registered by a developer with HUAWEI Developer. | Yes | string | Regular expression pattern: [0-9]{1,20} |
| Authorization | App-level access token (AT), which must be prefixed with **Bearer**. | Yes | string | Regular expression pattern: [0-9]{1,20} |
| Content-Type | This field has a fixed value of **application/json**. | Yes | string | Regular expression pattern: [0-9]{1,20} |
| Accept | This field has a fixed value of **application/json**. | Yes | string | Regular expression pattern: [0-9]{1,20} |

**(3) Request Message**

Name: requestBody

Mandatory: Yes

Type: OpenAccountBindReq

Description: Request message.

**(4) Response Message**

**Result Code 200**

Response body type: N/A

Description: Account binding successful.

**Result Code 400**

Response body type: ResultInfo

Description: Parameter verification failed. The code is**invalidParam**.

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

#### **5.3 API for Sending an Account Unbinding Result Notification**

**(1) Basic Information**

Method: POST

URL: /open-account-events/unbind

Note：

A developer's server uses this API to notify HUAWEI Ability Gallery of the result of an attempt to unbind a Huawei user's OpenID or UID from a developer's account.

**(2) Request Header**

| Header Field | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| x-appid | App ID registered by a developer with HUAWEI Developer. | Yes | string | Regular expression pattern: [0-9]{1,20} |
| Authorization | App-level access token (AT), which must be prefixed with **Bearer**. | Yes | string | Regular expression pattern: [0-9]{1,20} |
| Content-Type | This field has a fixed value of **application/json**. | Yes | string | Regular expression pattern: [0-9]{1,20} |
| Accept | This field has a fixed value of **application/json**. | Yes | string | Regular expression pattern: [0-9]{1,20} |

**(3) Request Message**

Name: requestBody

Mandatory: Yes

Type: OpenAccountUnbindReq

Description: Request message.

**(4)** **Response Message**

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

For result code 5*xx*, the client can try again using the exponential backoff strategy. The minimum retry interval is 1s.

#### **5.4 Basic Type Structure**

**(1) ResultCode**

Result type, which can be identified by the API caller in code.

| Type | Value Range |
| --- | --- |
| string | Enumerated values are**invalidParam**, **tokenExpire**, **authFailed**, **userNotFound**, **usageLimits**, and **backendError**. |

**(2) ResultDesc**

Error details which can be used for reference during error locating.

If **ResultCode** is **invalidParam**, **ResultDesc** describes the incorrect parameter, for example, **Parameter {} is invalid/should not be null/should be in [x,y]**.

If **ResultCode** is **tokenExpire**, **ResultDesc** describes the error, for example, **User AccessToken Expired**.

If **ResultCode** is **authFailed**, **ResultDesc** describes the restricted resource that is accessed, for example,**Forbid notify message of other app**.

If **ResultCode** is **userNotFound**, **ResultDesc** describes the error, for example, **User not found**.

If **ResultCode** is **usageLimits**, **ResultDesc** describes the restriction reason, for example, **Request per minutes exceeds max limit**.

If **ResultCode** is **backendError**, **ResultDesc** is set to **Return Backend server error** instead of an error description.

| Type | Value Range |
| --- | --- |
| string | / |

#### **5.5 Object Type Structure**

**(1) OpenAccountBindReq**

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| requestTime | UTC time when a request is sent, in *yyyymmddhhmmssSSS* format. | Yes | string | Regular expression pattern: [0-9]{17} |
| openId | ID used to associate a developer's account with a Huawei user's account. | Yes | string | Maximum length: 512 characters |
| abilityId | Ability ID | No | string | Maximum length: 128 characters |

**(2) OpenAccountUnbindReq**

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| requestTime | Time when an account binding request is sent, in *yyyymmddhhmmssSSS* format. This parameter is used to locate performance errors. | Yes | string | Regular expression pattern: [0-9]{17} |
| openId | ID used to associate a developer's account with a Huawei user's account. | Yes | string | Maximum length: 512 characters |

**(3) ResultInfo**

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| code | Result type, which can be identified by the API caller in code. | Yes | string(ResultCode) | / |
| desc | Error details which can be used for reference during error locating. If ResultCode is invalidParam, ResultDesc describes the incorrect parameter, for example, Parameter {} is invalid/should not be null/should be in [x,y]. If ResultCode is tokenExpire, ResultDesc describes the error, for example, User AccessToken Expired. If ResultCode is authFailed, ResultDesc describes the restricted resource that is accessed, for example, Forbid notify message of other app. If ResultCode is userNotFound, ResultDesc describes the error, for example, User not found. If ResultCode is usageLimits, ResultDesc describes the restriction reason, for example, Request per minutes exceeds max limit. If ResultCode is backendError, ResultDesc is set to Return Backend server error instead of an error description. | Yes | string(ResultDesc) | / |

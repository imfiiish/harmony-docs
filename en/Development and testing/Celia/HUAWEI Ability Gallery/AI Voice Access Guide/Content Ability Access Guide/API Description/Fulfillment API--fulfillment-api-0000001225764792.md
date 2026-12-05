---
title: "Fulfillment API"
source: https://developer.huawei.com/consumer/en/doc/doccenter-celia/fulfillment-api-0000001225764792
fileName: fulfillment-api-0000001225764792
lang: en
section: "Development and testing > Celia > HUAWEI Ability Gallery > AI Voice Access Guide > Content Ability Access Guide > API Description"
updated: "2023-10-13 00:35:57"
---
# Fulfillment API

#### **1. Overview**

This document describes the specifications for third-party service APIs to be integrated into HUAWEI Ability Gallery.

#### **2. Performance Requirements**

(1) The transactions per second (TPS) of a third-party API is greater than 2000.

(2) When the TPS reaches the maximum value, the delay of 99% of requests is shorter than 150 milliseconds.

(3) The success rate of calling an API is greater than 99.99%. The annual service interruption duration is within 20 minutes.

(4) Horizontal expansion can be implemented based on service development requirements.

#### **3. Security Requirements**

**Security Requirements**

#### **3.1 API Protocol and Header Fields**

API protocol: HTTPS

HTTPS certificate: Use a certificate issued by a legitimate CA. A self-signed certificate is not allowed.

Data format: Both requests and responses should be in JSON format.

Request method: POST

Packet compression: Responses should be compressed in GZ format to reduce bandwidth consumption.

Persistent connection: HTTP keep-alive is supported to avoid repeated TLS connection establishment. Huawei servers use persistent connections to call APIs.

The following is an example of a request header:

POST / HTTP/1.1

Content-Type : application/json;charset=UTF-8

Host : your.host.of.api

Accept : application/json

Accept-Charset : utf-8

Content-Length : 1024

#### **3.2 Identity Authentication**

APIs support identity authentication based on the Access Key ID/Secret Access Key (AK/SK) and OAuth identity authentication.

#### **3.3 AK/SK Authentication**

| Parameter | Type | M/O | Description |
| --- | --- | --- | --- |
| accessKey | String (64) | M | Access key that you enter in HUAWEI Ability Gallery. |
| sign | String (256) | M | Parameter signature: Base64(HMAC-SHA256(secretKey, ts)). In the signature, **SecretKey** indicates the secret access key that you enter in HUAWEI Ability Gallery. |
| ts | String (16) | M | Timestamp, which is used for encryption and cache penetration. The value is the number of milliseconds between the current computer time and 00:00:00 on January 1, 1970 (GMT). For example, the timestamp for 2018/1/1 08:00:00.000 is 1514764800000. |

1. Anti-replay

To prevent replay attacks, the server must verify that the absolute value of the difference between the timestamp specified by **ts** in the request and the current time is within a specified range.

For example, the absolute value (ABS) of the difference between the timestamp on the authentication server and that in the request packet is less than 15 minutes.

2. Signature algorithm

The following is a sample code for signature calculation. The server can perform identity authentication by calculating the signature based on the value of **ts** and checking whether the calculation result is the same as the signature in the request.

String secret = "Key";

String ts = "Obtain **ts** from the message header";

Mac mac = Mac.getInstance("HmacSHA256");

SecretKey secretKey = new SecretKeySpec(secret.getBytes(SystemCharsets.UTF_8), "HmacSHA256");mac.init(secretKey);

byte[] byteHMAC = mac.doFinal(ts.getBytes(SystemCharsets.UTF_8));

byte[] sign = Base64.getEncoder().encode(byteHMAC);

Example:

When **secret** is **2e3b71f5def64d95a727314f028bf5aa** and **ts** is **1547630863716**, the signature result should be: 6lFqepUu79KSxVCsrXyB/aLVFIdutsTLLx1cZjxDE4I=

3. OAuth Authentication

For details about OAuth2.0 protocol specifications, please visit the OAuth2.0 official website https://oauth.net/2/.

Currently, the Implicit Grant mode is used.

#### **4. API Response Size Limit**

(1) The total response size of an API should not exceed 24 KB.

(2) The speech response size should not exceed 8000 bytes.

(3) Size limits of the other fields are specified in their descriptions.

(4) Resource links (such as image and audio links) in APIs should use the HTTPS protocol.

#### **5. Privacy Requirements**

Provide a privacy notice, to be displayed when users use your ability.

Any other privacy requirements should be supplemented in the cooperation agreement.

#### **6. Error Codes and Description**

| HTTP Error Code | Description |
| --- | --- |
| 400 Bad Request | Invalid request. The server failed to understand the request due to the incorrect format. |
| 401 Unauthorized | Failed to authenticate the user identity. |
| 403 Forbidden | The server understood the request but rejected the access. |
| 404 Not found | The server did not find any content matching the requested URI. |
| 429 UsageLimits | Traffic is limited because the number of requests from the client has exceeded the quota. The client can try again later. |
| 500 Server Internal Error | The ability is unavailable because the server is faulty. |

If any of the above errors occur, use the **errorCode** and **errorMessage** parameters to specify the error code and description respectively in the response.

The following table lists values of **errorCode** and **errorMessage**.

| HTTP Status Code | errorCode | errorMessage | Try Again |
| --- | --- | --- | --- |
| 200 | 0 | Success | No |
| 400 | 1 | Invalid parameter | No |
| 400 | 2 | Incorrect signature | No |
| 400 | 3 | Too many parameters | No |
| 400 | 4 | Unsupported signature method | No |
| 400 | 5 | Invalid/Used timestamp parameter | No |
| 400 | 6 | Unsupported open api | No |
| 400 | 7 | Invalid AbilityId | No |
| 401 | 20 | Invalid user id | No |
| 401 | 41 | Invalid API key | No |
| 401 | 42 | Session key invalid or no longer valid | No |
| 401 | 43 | Access token invalid or no longer valid | No |
| 401 | 64 | Access token expired | No |
| 403 | 60 | No permission to access user data | No |
| 403 | 61 | No permission to access data for this referer | No |
| 500 | 101 | Unknown error | Yes |
| 500 | 102 | Server internal error | Yes |
| 500 | 103 | Service temporarily unavailable | Yes |
| 500 | 104 | Unknown error | Yes |
| 500 | 105 | Service temporarily unavailable | Yes |
| 200 | 10001 | Match domain for user's intent failed | No |
| 200 | 10002 | The NLP parsed error | No |
| 200 | 10003 | Match domain for user's intent failed | No |
| 200 | 10004 | Add NLP result exception in Huawei Decision Summary | No |
| 200 | 10005 | No domain identified | No |
| 200 | 10006 | No asrText or malformated | No |
| 200 | 10103 | DeviceId is null | No |
| 200 | 10105 | Request data format error | No |
| 200 | 10106 | Request body oversize | No |
| 200 | 10107 | Request data redundant field exists | No |
| 200 | 10108 | Request param is null | No |
| 200 | 10109 | Request deviceId is different | No |
| 200 | 10110 | Directive of ACCEPT_GRANT handle failed | No |
| 200 | 10111 | forceAccountLink is set, but no account link | No |
| 200 | 10112 | Weather query handle failed | No |
| 200 | 10113 | Resource invalid (expired or offline) | No |
| 200 | 9900001 | Invoke CP Client Unknown Error | Yes |

The following is the error code and description for a specific ability category.

| HTTP Status Code | errorCode | errorMessage | Category | Try Again |
| --- | --- | --- | --- | --- |
| 200 | 12001.taxi.lackTaxi | Lack of taxi | Taxi hailing | No |

#### **7. API List**

**API List**

#### **7.1 Server URL**

https://your.fulfillment.hostname/your/base/path

#### **7.2 Ability Fulfillment API**

**(1) Basic Information**

Method: POST

URL: /your/fulfillment/path/

Note: Call the fulfillment URL that you entered in HUAWEI Developer to carry ability fulfillment information.

**(2) Request Header**

| Header Field | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| Authorization | App-level access token (AT) for OAuth 2.0 authentication, which must be prefixed with **Bearer**. | Yes | string | Maximum length: 512 characters |
| accessKey | Fulfillment access key that you entered in HUAWEI Developer. | Yes | string | Maximum length: 64 characters |
| sign | Parameter signature: Base64(HMAC-SHA256(secretKey, ts)). In the signature, **secretKey** indicates the fulfillment secret access key that you entered in HUAWEI Developer. | Yes | string | Maximum length: 256 characters |
| ts | Timestamp, which is used for encryption and cache penetration. The value is the number of milliseconds between the current computer time and 00:00:00 on January 1, 1970 (GMT). | Yes | string | Maximum length: 16 characters |

**(3) Request Message**

Name: requestBody

Mandatory: Yes

Type: [FulfillmentReqBody](#EN-US_TOPIC_0000001225764792__p231838111317)

Description: Request message body.

Example:

```
{                                            
  "version": "1.0",
  "session": {
    "isNew": true,
    "sessionId": "123456"
  },
  "endpoint": {
    "auth": {
      "application": {
        "appId": "1d442031855e4e7d838dd838bfb2c429"
      },
      "user": {
        "accessToken": ""
      }
    },
    "device": {
      "deviceId": "80457851d442031855e4e7d838dd838bfb2c429474125"
    },
    "locale": "zh-CN",
    "audioPlayer": {
      "token": "efaaexsfxxfejxsexxsfsd",
      "posInMilliSeconds": 20,
      "playStatus": "PLAYING"
    }
  },
  "header": {
    "type": "IntentRequest",
    "timestamp": "15869741258"
  },
  "inquire": {
    "inquireId": "efd1f6ca-8fdf-11e8-9eb6-529269fb1459",
    "intent": {
      "name": "queryTrafficIntent ",
      "slots": {
        "departure": {
          "name": "departure",
          "values": [{
            "real": "39.664337"
          }]
        },
        "destination": {
          "name": "destination",
          "values": [{
            "real": "116.53323"
          }]
        }
      }
    },
    "utterance": {
      "type": "text",
      "original": "Please direct me from Nanjing South Railway Station to Nanjing University."
    }
  }
}
```

**(4) Response Message**

**Response Code: 200**

Response body type: [FulfillmentRspBody](#EN-US_TOPIC_0000001225764792__p1924018382312)

Description: The ability fulfillment is complete and the processing result is sent back.

Example:

```
{
    "version": "1.0",
    "reply": {
        "speech": {
            "type": "Text",
            "text": "Tour navigation: xxxx"
        },
        "displayText": "Tour navigation in progress",
        "isEndSession": false
    },
    "errorCode": "0",
    "errorMessage": "ok"
}
```

**Response Code: 400**

Response body type: [FulfillmentRspBody](#EN-US_TOPIC_0000001225764792__p1924018382312)

Description: Parameter verification failed.

**Response Code: 500**

Response body type: [FulfillmentRspBody](#EN-US_TOPIC_0000001225764792__p1924018382312)

Description: Internal server error.

#### **7.3 Basic Type Structure**

**(1) SkuIdDef**

Product ID

| Type | Value Range |
| --- | --- |
| string | Maximum length: 32 characters |

**(2) SkuState**

| Type | Value Range |
| --- | --- |
| string | Enumerated values: AVAILABLE, NO_SKU, BOUGHT, CONFLICTED |

**(3) OrderMemberRight**

| Type | Value Range |
| --- | --- |
| / | / |

**(4) RightSyncResultCode**

| Type | Value Range |
| --- | --- |
| string | Enumerated values: SUCCESS, NO_RIGHT, CONFLICTED |

#### **7.4 Object Type Structure**

**(1) FulfillmentReqBody**

Request body. The structure type of **inquire** is determined based on the value of **header.type**.

IntentRequest → **inquire** uses the IntentRequest type.

Directive → **inquire** uses the Directive type.

Account.QueryAccountDetailRequest → **inquire** uses the QueryAccountDetailRequest type.

Charge.SyncOrderRightRequest → **inquire** uses the SyncOrderRightRequest type.

Charge.QueryRightRequest →**inquire** uses the QueryRightRequest type.

Charge.ConsumeVoucherRequest →**inquire** uses the ConsumeVoucherRequest type.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| version | Request version number. The default value is **1.0**. | Yes | string | Maximum length: 16 characters |
| session | Session information. | No | [Session](#EN-US_TOPIC_0000001225764792__p18545020141716) | / |
| endpoint | Information on the device side. | Yes | [Endpoint](#EN-US_TOPIC_0000001225764792__p8126124892011) | / |
| header | Request header. | Yes | [FulfillmentHeader](#EN-US_TOPIC_0000001225764792__p1393210115819) | / |
| inquire | / | Yes | Any of the following structures is used: [IntentRequest](#EN-US_TOPIC_0000001225764792__p19681125617108), [QueryAccountDetailRequest](#EN-US_TOPIC_0000001225764792__p10328197102115), [QueryRightRequest](#EN-US_TOPIC_0000001225764792__p114314431819), [SyncOrderRightRequest](#EN-US_TOPIC_0000001225764792__p2715121101019), [ConsumeVoucherRequest](#EN-US_TOPIC_0000001225764792__p19508101262812) | / |

**(2) Session**

Session information.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| isNew | When a user initiates a new session, set this parameter to **true**. For subsequent requests in the session, set this parameter to **false**. | Yes | boolean | / |
| sessionId | Unique ID of a session. A session may involve multiple rounds of interactions. | Yes | string | Maximum length: 128 characters |
| attributes | Temporary session data. This parameter is optional if **session.isNew** is set to **true**. The server will return a value of**attributes** in the response. When the client sends another request in the same session, it must carry the same **attributes** value. | No | string | Maximum length: 102400 characters |

**(3) Endpoint**

Information on the device side.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| auth | User identity information. | No | [Auth](#EN-US_TOPIC_0000001225764792__p1740312384223) | / |
| device | Device information. | Yes | [Device](#EN-US_TOPIC_0000001225764792__p239041017366) | / |
| audioPlayer | Status information about the audio player. | No | [AudioPlayerState](#EN-US_TOPIC_0000001225764792__p36154463518) | / |
| locale | User's language. | No | string | Maximum length: 32 characters |
| sysLocale | System language. | No | string | Maximum length: 32 characters |
| countryCode | Home country/area code. | No | string | Maximum length: 8 characters |
| roamingCountryCode | Visited country/area code. Mandatory for versions outside China. | No | string | Maximum length: 8 characters |
| playerPkgName | App package name of the active audio and video player. | No | string | Maximum length: 255 characters |

**(4) Auth**

User identity information.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| apiAccessToken | AT allocated by Huawei OAuth server to a user. | No | string | Maximum length: 512 characters |
| application | App information. | No | [Application](#EN-US_TOPIC_0000001225764792__p1885718115335) | / |
| user | User information. | No | [User](#EN-US_TOPIC_0000001225764792__p289010468348) | / |

**(5) Application**

App information.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| appId | Ability ID. You can view the ability ID in HUAWEI Developer. Note: The ability ID varies in the commissioning and production environments. | No | string | Maximum length: 128 characters |

**(6) User**

User information.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| accessToken | AT allocated by your OAuth server to a Huawei user after the user completes account binding. | No | string | Maximum length: 512 characters |

**(7) Device**

Device information.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| deviceId | Unique device ID. Currently, the value is a pseudo-ID generated by Huawei for each developer based on the device ID. | No | string | Maximum length: 512 characters |
| supportedInterfaces | List of supported output API types. | No | [SupportedInterface](#EN-US_TOPIC_0000001225764792__p76691791604)[] | Maximum number of items: 16 |
| location | Geographical location of a device. | No | [Location](#EN-US_TOPIC_0000001225764792__p11670302316) | / |
| clientIp | Device IP address. | No | string | Maximum length: 32 characters |

**(8) AudioPlayerInterface**

Audio player output API.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| playerType | Player type. | No | string | Enumerated values: HW_APP, HW_SPEAKER_SDK |

**(9) SupportedInterface**

List of supported output API types.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| audioPlayerInterface | Audio player output API. | No | [AudioPlayerInterface](#EN-US_TOPIC_0000001225764792__p45471914144411) | / |

**(10) Location**

Geographical location information.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| locationSystem | Coordinate system of location data. The options are **BD09LL** (Baidu's coordinate system), **GCJ02** (coordinate system formulated by Chinese State Bureau of Surveying and Mapping), and **WGS84** (GPS coordinate system). | Yes | string | Enumerated values: BD09LL, GCJ02, WGS84 |
| latitude | Latitude in *ddd.dddddd* format. Example: 42.234623 | Yes | string | Maximum length: 10 characters |
| longitude | Longitude in *ddd.dddddd* format. Example: 102.103239 | Yes | string | Maximum length: 10 characters |

**(11) AudioPlayerState**

Status information about the audio player.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| token | Token for playing audio resources. | No | string | Maximum length: 1024 characters |
| posInMilliSeconds | Current playback progress, in milliseconds. | No | long | / |
| playStatus | Audio playback status. The options are **PLAYING** (playing), **PAUSED** (paused), **FINISHED** (playback completed), **BUFFER_UNDERRUN** (loading), and **IDLE** (not playing). | No | string | Maximum length: 128 characters |

**(12) FulfillmentHeader**

Request header.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| type | Structure type of **inquire** in the request body, for example, **IntentRequest** and **Charge****.**. | Yes | string | Maximum length: 128. Enumerated values: IntentRequest, Directive, Account.QueryAccountDetailRequest, Charge.SyncOrderRightRequest, Charge.QueryRightRequest, Charge.ConsumeVoucherRequest |
| timestamp | Request timestamp in seconds. The value is a digital string. For example, you could use **System.currentTimeMillis()*1000** to obtain the value. | No | string | Maximum length: 64 characters |

**(13) IntentRequest**

Intent request.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| inquireId | Unique ID of a request. | Yes | string | Maximum length: 128 characters |
| dialogState | Current session status. The options are**STARTED** (started),**IN_PROGRESS** (in progress), and **COMPLETED** (completed). | No | string | Maximum length: 64 characters |
| intent | Intent information. | Yes | [Intent](#EN-US_TOPIC_0000001225764792__p155371730201318) | / |
| utterance | Original text of a user request. | No | [Utterance](#EN-US_TOPIC_0000001225764792__p104924142811) | / |

**(14) Intent**

Intent information.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| name | Intent name. This parameter is applicable to dialog abilities. Enter the intent name configured on the BOT platform. | No | string | Maximum length: 512 characters |
| confirmStatus | Confirmation status of an intent. The options are **NONE** (not confirmed), **CONFIRMED** (confirmed), and **DENIED** (denied). If this parameter is set to **CONFIRMED** or**DENIED**, set **dialogState** to **COMPLETED**. | No | string | Enumerated values: NONE, CONFIRMED, DENIED |
| apiKey | API key used to call ability fulfillment. This parameter is applicable to content abilities. | No | string | Maximum length: 128 characters |
| slots | List of slot information. | No | [Slots](#EN-US_TOPIC_0000001225764792__p31307231714) | / |

**(15) Slots**

List of slot information.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| <Customized> | Slot. | No | [Slot](#EN-US_TOPIC_0000001225764792__p1470153313207) | / |

**(16) Slot**

Slot.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| name | Slot name. | Yes | string | Maximum length: 512 characters |
| values | Slot value list. | Yes | [SlotValue](#EN-US_TOPIC_0000001225764792__p639742842315)[] | Minimum number of items: 0. Maximum number of items: 100 |
| confirmStatus | Confirmation status of a slot. The options are **NONE** (not confirmed), **CONFIRMED** (confirmed), and **DENIED** (denied). | No | string | Enumerated values: NONE, CONFIRMED, DENIED |
| isLastOne | Indicates whether a slot is added to the current round of interaction. This parameter is applicable to dialog abilities and used when multiple rounds of interactions are involved. The options are**true**(added to the current round of interaction) and**false** (inherited from the previous round of interaction). | No | boolean | / |

**(17) SlotValue**

Slot value.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| origin | Original value, for example, **tomorrow**. | No | string | Maximum length: 256 characters |
| real | Value after conversion, for example, **2018-01-01**. | No | string | Maximum length: 256 characters |
| origPronounce | Slot value pronunciation. | No | string | Maximum length: 256 characters |
| extendValue | Extended information of the slot. It consists of structured slot value data. | No | object | / |

**(18) Utterance**

Original text of a user request.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| type | Request type. The default value is **text**. | No | string | Maximum length: 32 characters |
| original | Original request information converted based on the request type. | Yes | string | Maximum length: 1000 characters |

**(19) FulfillmentRspBody**

Response body.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| version | Request version number. The default value is **1.0**. | Yes | string | Maximum length: 16 characters |
| sessionAttributes | Customized session attribute, which will be carried in the next request through **session.attributes** of the same session. | No | string | Maximum length: 102400 characters |
| reply | Query result. | Yes | [Reply](#EN-US_TOPIC_0000001225764792__p1924393318348) | / |
| intentRevise | Intent result to give as feedback to Huawei. If a skill can use your resources to better understand the current query, you can modify the corresponding slot and return this parameter as feedback. Huawei will then optimize the intent parsing model for a subsequent query. | No | [IntentRevise](#EN-US_TOPIC_0000001225764792__p1045110431926) | / |
| errorCode | Result code. | Yes | string | Maximum length: 32 characters |
| errorMessage | Result description. | Yes | string | Maximum length: 256 characters |

**(20) Reply**

Query result.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| speech | Speech. | No | [Speech](#EN-US_TOPIC_0000001225764792__p1632835019372) | / |
| reprompt | If a user does not provide speech input as required or the system fails to parse the speech input of the user into any intent, the content specified by **reprompt** is played. The definition of the**reprompt.speech** parameter is the same as that provided above. | No | [Reprompt](#EN-US_TOPIC_0000001225764792__p5723545164115) | / |
| isEndSession | Indicates whether to end a session. | Yes | boolean | / |
| commands | A set of commands used to instruct an API (such as **AudioPlayer**) to perform a device-level operation. The value varies according to the request type. | No | [Command](#EN-US_TOPIC_0000001225764792__p179251510454)[] | Maximum number of items: 10 |
| displayText | Text message displayed on the UI. | No | string | Maximum length: 512 characters |

**(21) Speech**

Speech information.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| type | Output speech type. The options are **TEXT** (plaintext) and **SSML** (SSML text). | Yes | string | Enumerated values: TEXT, SSML |
| text | Plain text to be presented to a user. This parameter is valid only when **type** is set to **TEXT**. | No | string | Maximum length: 8192 characters |
| ssml | SSML text to be presented to a user. This parameter is valid only when **type** is set to **SSML**. Note: If the SSML text contains more than 512 characters, it must be segmented without destructing the speech meaning. | No | string | Maximum length: 8192 characters |

**(22) Reprompt**

If a user does not provide speech input as required or the system fails to parse the speech input of the user into any intent, the content specified by **reprompt**is played.

The definition of the **reprompt.speech** parameter is the same as that provided above.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| speech | Speech information. | No | [Speech](#EN-US_TOPIC_0000001225764792__p1632835019372) | / |

**(23) Command**

Fulfillment result command. The matched body type is found based on the namespace and name of the head.

Render, DisplayTemplate → DisplayTemplateCommandBody,

Interaction, Applink → ApplinkCommandBody

Render, Hint → RenderHintCommandBody

Account, AccountDetail → AccountDetailCommandBody

Charge, SyncOrderRight → SyncOrderRightCommandBody

Charge, QueryRight → QueryRightCommandBody

Charge, ConsumeVoucher → ConsumeVoucherCommandBody

Custom, SendCommand → SendCommandBody

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| head | / | Yes | [CommandHead](#EN-US_TOPIC_0000001225764792__p218753517478) | / |
| body | / | No | Any of the following structures is used: [DisplayTemplateCommandBody](#EN-US_TOPIC_0000001225764792__p1525418271522), [ApplinkCommandBody](#EN-US_TOPIC_0000001225764792__p138431055019), [RenderHintCommandBody](#EN-US_TOPIC_0000001225764792__p829123034915), [AccountDetailCommandBody](#EN-US_TOPIC_0000001225764792__p13605746132118), [SyncOrderRightCommandBody](#EN-US_TOPIC_0000001225764792__p14992394167), [QueryRightCommandBody](#EN-US_TOPIC_0000001225764792__p11149113310193), [ConsumeVoucherCommandBody](#EN-US_TOPIC_0000001225764792__p1995770153017), [SendCommandBody](#EN-US_TOPIC_0000001225764792__p14517645173116) | / |

**(24) CommandHead**

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| namespace | Command namespace. | Yes | string | Maximum length: 128 characters |
| name | Command name. | Yes | string | Maximum length: 128 characters |

**(25) RenderHintCommandBody**

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| hints | / | No | [Hint](#EN-US_TOPIC_0000001225764792__p1192318447505)[] | / |

**(26) Hint**

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| type | Lead word type. The value is fixed at **PlainText**. | No | string | / |
| text | Lead word text. | No | string | / |

**(27) DisplayTemplateCommandBody**

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| templateType | Please refer to [Ability Category Schema Definition](https://developer.huawei.com/consumer/en/doc/distribution/service/ability-category-schema-0000001269764933#section18426142613510), For a category card template, the parameter is set to the API key. For a general card template, the options are: - BasicTextTemplate#Plain Text Template - BasicImageDetailTemplate#Graphic Template - ImageGridTemplate#GridTemplate - FullImageTemplate#FullImageTemplate - ListTemplate#ListTemplate | No | string | / |
| templateContent | Template content definition. The content varies according to the type. For details about the template schema, please refer to *Ability Category Schema Definition*. | No | [TemplateContentDef](#EN-US_TOPIC_0000001225764792__p1936119467542) | / |
| interactionExtend | Link used to redirect a user when the user taps a card, which can be a web URL, deep link to a native app, or deep link to a quick app. The value must be the same as that you entered during skill development, because it will be used for verification. | No | [ApplinkInteractionItem](#EN-US_TOPIC_0000001225764792__p87671323135510)[] | / |

**(28) TemplateContentDef**

Template content definition. The content varies according to the type. For details about the template schema, please refer to *Ability Category Schema Definition*.

None.

**(29) ApplinkInteractionItem**

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| appLinkType | Associated app type. The options are **0** (native app), **1** (quick app), and **2** (HTML5 app). | No | long | Enumerated values: 0, 1, and 2 |
| appName | App name. This parameter is optional if **appLinkType** is set to **2**. | No | string | Maximum length: 256 characters |
| appPackage | App package. This parameter is optional if **appLinkType** is set to **2**. | No | string | Maximum length: 256 characters |
| miniVersion | Earliest version number of a native app. This parameter is optional if**appLinkType** is set to **2**. | No | string | Maximum length: 256 characters |
| minPlatformVersion | Minimum version number of the fast app engine. This parameter is mandatory if **appLinkType** is set to **1**. | No | long | / |
| minAndroidAPILevel | Minimum Android API level. This parameter is mandatory if **appLinkType** is set to **0**. | No | string | Maximum length: 256 characters |
| linkUrl | URL to which a user is redirected from a card. The value will be assembled in the server URL. | No | string | Maximum length: 512 characters |
| icon | Icon URL. | No | string | Maximum length: 512 characters |
| brief | Description. | No | string | Maximum length: 512 characters |

**(30) ApplinkCommandBody**

The following is an example of deep link response, which is used to fill in the **commands** structure returned to the device.

```
{
    "head": {
        "namespace": "Interaction",
        "name": "AppLink"
    },
    "body": {
        "interaction": [
          {
            "appLinkType": 0,
            "appName": "XX live",
            "icon": "https://hagres-drcn.dbankcdn.com/15530521248343d832bda97f64c47b49aac97c4d44086.png",
            "brief": null,
            "appPackage": "com.xxx.yyy",
            "miniVersion": 216,
            "minPlatformVersion": null,
            "minAndroidAPILevel": 24,
            "linkUrl": "xxdeeplink://?type=4&room_id=19223"
          }
      ]
    }
}
```

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| interaction | Link used to redirect a user when the user taps a card, which can be a web URL, deep link to a native app, or deep link to a quick app. The value must be the same as that you entered during skill development, because it will be used for verification. | No | [ApplinkInteractionItem](#EN-US_TOPIC_0000001225764792__p87671323135510)[] | Minimum number of items: 1. Maximum number of items: 3 |

**(31) IntentRevise**

Intent result to give as feedback to Huawei. If a skill can use your resources to better understand the current query, you can modify the corresponding slot and return this parameter as feedback. Huawei will then optimize the intent parsing model for a subsequent query.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| intent | Intent information. | No | [Intent](#EN-US_TOPIC_0000001225764792__p155371730201318) | / |

**(32) SkuInfo**

SKU information.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| skuId | Product ID. | Yes | string([SkuIdDef](#EN-US_TOPIC_0000001225764792__p164196128814)) | / |
| skuName | Product name. | Yes | string | Maximum length: 32 characters; regular expression pattern: [a-zA-z0-9\u4E00-\u9FA5-_]* |
| skuState | / | Yes | string([SkuState](#EN-US_TOPIC_0000001225764792__p18651171517916)) | / |
| skuDesc | Product description. | Yes | string | Maximum length: 64 characters; regular expression pattern: [a-zA-z0-9\u4E00-\u9FA5-_]* |
| amount | Amount to be paid. | Yes | string | Maximum length: 10 characters |
| currency | Currency. Default value: **CNY** | Yes | string | Maximum length: 8 characters |
| country | Country. Default value: **CN** | Yes | string | Maximum length: 8 characters |

**(33) OrderCommandBody**

Purchase command response.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| skuInfo | SKU information. | No | [SkuInfo](#EN-US_TOPIC_0000001225764792__p715510221444) | / |

**(34) OrderRight**

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| skuId | Product ID. | Yes | string([SkuIdDef](#EN-US_TOPIC_0000001225764792__p164196128814)) | / |
| amount | Amount to be paid. | Yes | string | Maximum length: 128 characters |
| currency | Currency. | Yes | string | Maximum length: 8 characters |
| orderId | Purchase order ID. If order IDs are the same, it is considered that the API is repeatedly called so idempotent is returned. | Yes | string | Maximum length: 64 characters |
| boughtTime | Time in *yyyyMMddHHmmssSSS* format. | Yes | string | Regular expression pattern: [0-9]{17} |
| memberRights | / | No | [OrderMemberRight](#EN-US_TOPIC_0000001225764792__p399512189107)[] | Maximum number of items: 10 |
| resourceRights | Resource information related to the current rights redemption. | No | [SkuResourceRight](#EN-US_TOPIC_0000001225764792__p131642026158)[] | Maximum number of items: 10 |

**(35) SyncOrderRightRequest**

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| orderRight | / | Yes | [OrderRight](#EN-US_TOPIC_0000001225764792__p19544141217810) | / |

**(36) OrderRightSyncResult**

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| resultCode | / | Yes | string([RightSyncResultCode](#EN-US_TOPIC_0000001225764792__p480744961117)) | / |
| cpOrderId | Order ID generated by the CP, which is used for reconciliation. | No | string | Maximum length: 64 characters |
| memberRights | Member information related to the current rights redemption. | No | [MemberRight](#EN-US_TOPIC_0000001225764792__p227313148262)[] | Maximum number of items: 10 |
| resourceRights | Resource information related to the current rights redemption. | No | [SkuResourceRight](#EN-US_TOPIC_0000001225764792__p131642026158)[] | Maximum number of items: 10 |

**(37) SkuResourceRight**

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| resourceType | Resource Type | No | string | Enumerated value: ADBK |
| resourceId | Resource ID, which corresponds to **contentCode** of the audio class. | No | string | Maximum length: 32 characters; regular expression pattern: [a-zA-Z0-9\-\_]+ |

**(38) SyncOrderRightCommandBody**

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| syncResult | / | Yes | [OrderRightSyncResult](#EN-US_TOPIC_0000001225764792__p1451653411110) | / |

**(39) QueryRightRequest**

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| queryMemberRight | Indicates whether to query member rights. | Yes | boolean | / |

**(40) QueryRightCommandBody**

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| memberRights | / | Yes | [MemberRight](#EN-US_TOPIC_0000001225764792__p227313148262)[] | Maximum number of items: 10 |

**(41) QueryAccountDetailRequest**

None.

**(42) AccountDetailCommandBody**

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| account | Account details. | Yes | [AccountDetail](#EN-US_TOPIC_0000001225764792__p530945292410) | / |

**(43) AccountBase**

Basic user information.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| nickName | User nickname to be displayed. | No | string | Maximum length: 256 characters |
| gender | / | No | string | Enumerated values: MALE, FEMALE, UNKNOWN |
| avatarUrl | Icon URL. | No | string | Maximum length: 512 characters |

**(44) AccountDetail**

Account details.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| base | Basic user information. | No | [AccountBase](#EN-US_TOPIC_0000001225764792__p998715732315) | / |

**(45) MemberRight**

A type of member information.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| memberType | Member type, which is an agreed enumerated value. The agreed value cannot be modified. | Yes | string | Maximum length: 16 characters |
| memberName | Member name to be displayed. | No | string | Maximum length: 16 characters |
| beginTime | Bundle start time (UTC). Time in *yyyyMMddHHmmssSSS* format. | No | string | Regular expression pattern: [0-9]{17} |
| endTime | Bundle end time (UTC). Time in *yyyyMMddHHmmssSSS* format. | Yes | string | Regular expression pattern: [0-9]{17} |

**(46) ConsumeVoucherRequest**

Voucher code redemption request.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| voucherCode | Voucher code for redemption. | Yes | string | Maximum length: 1024 characters |

**(47) ConsumeVoucherCommandBody**

Voucher code redemption result.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| cpUserId | CP's user ID. | No | string | / |
| consumeResult | Redemption result. | No | string | Enumerated values: SUCCESS, EXPIRED, NOT_STARTED, USED, NOT_EXIST, DEVICE_NOT_ACTIVE |

**(48) SendCommandBody**

Sending a customized command.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| payload | / | Yes | string | Maximum length: 10240 characters |

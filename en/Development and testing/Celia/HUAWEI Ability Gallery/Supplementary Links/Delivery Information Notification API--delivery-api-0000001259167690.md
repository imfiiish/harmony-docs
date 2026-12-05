---
title: "Delivery Information Notification API"
source: https://developer.huawei.com/consumer/en/doc/doccenter-celia/delivery-api-0000001259167690
fileName: delivery-api-0000001259167690
lang: en
section: "Development and testing > Celia > HUAWEI Ability Gallery > Supplementary Links"
updated: "2023-10-13 00:35:57"
---
# Delivery Information Notification API

#### **1. Basic Information**

This API is provided by HUAWEI Ability Gallery to notify users of delivery information.

Each request must contain the following header fields:

Accept: application/json

Content-Type: application/json

**(1) Delivery Information Notification API**

**(2) Basic Information**

Method: POST

China: https://hag.hicloud.com/logistics-callback/v1/express-events/notify

Europe: https://hag-eu.cloud.huawei.com/logistics-callback/v1/express-events/notify

Asia Africa and Latin America: https://hag-sg.cloud.huawei.com/logistics-callback/v1/express-events/notify

Russia: https://hag-ru.cloud.huawei.com/logistics-callback/v1/express-events/notify

![](https://communityfile-drcn.op.dbankcloud.cn/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20231012162922.08133497351572642409894498732722:50001231000000:2800:3A6805989F514F3F431EFF2DBFB843DB48EED241C8BC538FCA229A99BC906647.png?needInitFileName=true?needInitFileName=true)

Express companies can use this API to notify users of delivery information updates.

**(3) Request Header**

| Header Field | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| x-appid | App ID registered by a developer with HUAWEI Developer. | No | string | Regular expression pattern: [0-9]{1,20} |
| x-ability-id | ID of the ability released by a developer in HUAWEI Ability Gallery. | Yes | string | / |
| x-access-key | / | Yes | string | / |
| x-sign | Parameter signature: Base64(HMAC-SHA256(secretKey, ts)). | Yes | string | Regular pattern: [A-Za-z0-9+/]{1,256}[=]{0,2} |
| x-ts | Timestamp, which is used for encryption and cache penetration. The value is the number of milliseconds between the current computer time and 00:00:00 on January 1, 1970 (GMT). | Yes | string | Maximum length: 16 characters |

**(4) Request Message**

Name: requestBody

Mandatory: Yes

Type: NotifyExpressEventReq

Description: Request message.

**(5) Response Message**

**Result Code 200**

Response body type: N/A

Description: A notification request sent successfully. (HUAWEI Ability Gallery will asynchronously process the request. If an exception occurs during processing, HUAWEI Ability Gallery will discard the request.)

**Result Code 400**

Response body type: ResultInfo

Description: Parameter verification failed. The code is invalidParam.

**Result Code 401**

Response body type: ResultInfo

Description: The gateway authentication result indicates that the app-level AT has expired or is invalid, and a new AT is needed.

**Result Code 403**

Response body type: ResultInfo

Description: The gateway authentication result indicates that the developer does not have permission to call abilities provided by HUAWEI Ability Gallery.

**Result Code 404**

Response body type: ResultInfo

Description: The user does not exist. The code is user NotFound. This result code indicates that the user's account has been unbound in HUAWEI Ability Gallery. The developer's server should unbind the user's account, and stop sending event notifications to the user.

**Result Code 429**

Response body type: ResultInfo

Description: Traffic is limited because the number of client requests has exceeded the quota. The code is usageLimits. The client can try again using the exponential backoff strategy. The minimum retry interval is 30s.

**Result Code 500**

**Response body type: ResultInfo**

Description: Internal server error. The code is backend Error. The client can try again using the exponential backoff strategy. The minimum retry interval is 1s.

**Other Result Codes**

Response body type: ResultInfo

Description: Other errors. For result code 4*xx*, the client error must be located and resolved according to the error message.

For result code 5*xx*, the client can try again using the exponential backoff strategy. The minimum retry interval is 1s.

#### **2. Basic Type Structure**

**ResultCode**

Result type, which can be identified by the API caller in code.

| Type | Value Range |
| --- | --- |
| string | Enumerated values are invalidParam, tokenExpire, authFailed, userNotFound, usageLimits, and backendError. |

**ResultDesc**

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

#### **3. Object Type Structure**

**Object Type Structure**

#### **3.1 NotifyExpressEventReq**

Example of a request sent by an express company to notify a user of the delivery status update:

```
{
  "requestTime": "20190429163400000",
  "requestId": "efd1f6ca-8fdf-11e8-9eb6-529269fb1459",
  "trackingNo": "12345678",
  "phoneNo": "13911111111",
  "operateDescription": "Signing for reception",
  "operateMessage": "The user has signed for reception.",
  "messageAlert": "Package collected.",
  "invalidTime": "20190515163400",
  "operateTime": "20190429163400",
  "vendor": "SF",
  "state": "CONSIGN",
  "packageInfo": {
    "orderInfo": [
      {
        "merchant": "JD",
        "orderLink": {
          "webURL": "web url",
          "deepLink": {},
          "quickApp": {}
        },
        "commodityInfo": [
          {
            "productId": "12345678",
            "productName": "XXX product",
            "productImageUrl": {
              "small": {
                "url": "https://imageurl/small.jpg",
                "widthPixels": 80,
                "heightPixels": 80
              },
              "medium": {
                "url": "https://imageurl/medium.jpg",
                "widthPixels": 120,
                "heightPixels": 120
              },
              "large": {
                "url": "https://imageurl/large.jpg",
                "widthPixels": 256,
                "heightPixels": 256
              }
            },
            "productDetailLink": {
              "webURL": "web url",
              "deepLink": {},
              "quickApp": {}
            }
          }
        ]
      }
    ]
  }
}
```

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| requestTime | UTC time when a request is sent, in *yyyymmddhhmmssSSS* format. | Yes | string | Regular expression pattern: [0-9]{17} |
| requestId | Unique ID of an event, based on which a resent request or a message to be revoked can be identified. The server will reject resent requests. To enable the server to identify them, the client which supports request resending must ensure that the value of requestId in a resent request is the same as that in the original request. In other cases, the client must ensure that the value of requestId is unique in each message. It is recommended that this parameter be set to the UUID. | Yes | string | Regular expression pattern: [a-zA-Z0-9-]{1,64} |
| trackingNo | Express tracking number corresponding to the current notification. | Yes | string | / |
| encryptedPhoneNo | Encrypted recipient mobile number. Encryption algorithm: AES-128-GCM Key: secret key of the ability released by the CP on HUAWEI Ability Gallery | Yes | string | / |
| encryptedSenderPhoneNo | Encrypted recipient mobile number. Encryption algorithm: AES-128-GCM Key: secret key of the ability released by the CP on HUAWEI Ability Gallery | Yes | string | / |
| phoneNo | Recipient mobile number. | No | string | / |
| operateDescription | Operation type in the latest message, for example, package collected. | No | string | / |
| operateMessage | Details of the latest delivery status, for example, "Courier *XXX* from the *XX* company has collected the package." | Yes | string | / |
| messageAlert | Description of the latest delivery status. | No | string | / |
| invalidTime | UTC expiration time of a delivery message, in *yyyyMMddHHmmss* format. | No | string | Regular expression pattern: [0-9]{14} |
| operateTime | UTC time when a delivery operation corresponding to the current notification is performed, such as package collection time, in *yyyyMMddHHmmss* format. | Yes | string | Regular expression pattern: [0-9]{14} |
| vendor | Express company name. | Yes | string | Enumerated values: POST, EMS, EYB, STO, YTO, YUNDA, ZJS, DBKD, ZTO, HTKY, TTKDEX, SF, CNEX, POSTB, QFKD, UC, GTO, ANE56, SURE, LB, AIR, HOAU, UAPEX, XLOBO, YCT, BJCS, XFWL, GZFY, XB, ZTKY, RFD, JDKD, 4PX, ANE66, ARAMEX, ASENDIA, BESTQJT, BLSYZ, BLYZ, CAE, CHENGBANG, CITYLINK, CNPOSTGJ, COE, CRE, CXCOD, DBL, DHL, DHLCN, DHLDE, DTW, EES, EMSGJ, EPOST, EWINSHINE, FAST, FEC, FEDEX, FEDEXCN, FEDEXUS, FGYZ, FJSFWLJTYXGS, GZLT, HLWL, HQKY, HUANGMAJIA, HZABC, JDYWL, JIAJI, JIAYI, JKYZ, KERRYEAS, KYE, LTS, MANCOWL, MBEX, MYAAE, OCS, ONTRAC, POSTAE, POSTAL, POSTAM, POSTAR, POSTAT, POSTAU, POSTBG, POSTBR, POSTBY, POSTCH, POSTCL, POSTCO, POSTEE, POSTES, POSTFI, POSTHR, POSTHU, POSTIN, POSTIT, POSTLB, POSTLV, POSTMD, POSTMK, POSTMT, POSTMU, POSTNO, POSTPK, POSTPT, POSTSA, POSTSE, POSTSI, POSTSK, POSTSRB, POSTTH, POSTTR, POSTUA, POSTZA, QRT, RBYZEMS, ROYALMAIL, RRS, RUSTON, SAD, SANTAI, SERPOST, SHENGHUI, SNWL, SPSR, SUIJIAWL, SZKKE, SZML56, SZSA56, TMS56, TNT, UPS, USPS, XBWL, YCKY, YFEXPRESS, YTZG, YWWL, and ZMKM |
| state | Delivery status. The options are CONSIGN (to be collected), ACCEPT (collected), TRANSPORT (in transit), DELIVERING (in delivery), AGENT (delivered to locker), FINISH (signed), REJECT (rejected), FAILED (abnormal), and RETURN (returned). | Yes | string | Maximum length: 15 characters. The enumerated values are CONSIGN, ACCEPT, TRANSPORT, DELIVERING, AGENT, FINISH, REJECT, FAILED, and RETURN. |
| packageInfo | Package information. | No | PackageAdditionalInfo | / |
| multiLanguageInfo | Multi-language description of the current package. | No | [LogisticsMultiLangugeInfo](#section1127415493519) | / |

#### **3.2 ResultInfo**

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| code | Result type, which can be identified by the API caller in code. | Yes | string(ResultCode) | / |
| desc | Error details which can be used for reference during error locating. If ResultCode is invalidParam, ResultDesc describes the incorrect parameter, for example, Parameter {} is invalid/should not be null/should be in [x,y]. If ResultCode is tokenExpire, ResultDesc describes the error, for example, User AccessToken Expired. If ResultCode is authFailed, ResultDesc describes the restricted resource that is accessed, for example, Forbid notify message of other app. If ResultCode is userNotFound, ResultDesc describes the error, for example, User not found. If ResultCode is usageLimits, ResultDesc describes the restriction reason, for example, Request per minutes exceeds max limit. If ResultCode is backendError, ResultDesc is set to Return Backend server error instead of an error description. | Yes | string(ResultDesc) | / |

#### **3.3 PackageAdditionalInfo**

Additional information related to a package, such as product information, which can be supplemented later.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| orderInfo | Order and product information related to a package. | No | PackageOrderInfo[] | / |

#### **3.4 PackageCommodityInfo**

Product information related to a package.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| productId | Product ID. | No | string | Maximum length: 50 characters |
| productName | Product name. | No | string | Maximum length: 50 characters |
| productImageUrl | Product image URL. | No | ImageInfo | / |
| productDetailLink | Link to product details. | No | Interaction | / |
| multiLanguageInfo | Product description in multiple languages. | No | [ProductMultiLanguageInfo](#section1758221471) | / |

#### **3.5 PackageOrderInfo**

Order information related to a package.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| merchant | Merchant information. The options are JD, TMALL, and VMALL. | No | string | Maximum length: 20 characters. The enumerated values are JD, TMALL, and VMALL. |
| orderId | Order number. | No | string | Maximum length: 64 characters |
| orderLink | Link to an order. | No | Interaction | / |
| commodityInfo | Product information related to a package. | No | PackageCommodityInfo[] | / |

#### **3.6 Interaction**

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| webURL | HTML5 link to be redirected when a card is tapped. The value must be an HTTPS URL. | No | string | Maximum length: 512 characters |
| deepLink | Information related to the redirection to a native app. | No | NativeAppLinkInteraction | / |
| quickApp | Information related to the redirection to a quick app. | No | QuickAppLinkInteraction | / |

#### **3.7 NativeAppLinkInteraction**

Information related to the redirection to a native app.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| url | Deep link to a native app. | Yes | string | Maximum length: 512 characters |
| appName | App name. | No | string | Maximum length: 256 characters |
| appPackage | App package name. | Yes | string | Maximum length: 256 characters |
| minVersion | Earliest version number of a native app. | Yes | long | / |
| minAndroidAPILevel | Minimum Android API level. | No | long | / |

#### **3.8 QuickAppLinkInteraction**

Information related to the redirection to a quick app.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| url | Deep link to a quick app. | Yes | string | Maximum length: 512 characters |
| minPlatformVersion | Earliest version number of Huawei Quick App Loader. | Yes | long | / |
| minVersion | Earliest version number of a quick app. | Yes | long | / |

#### **3.9 ImageInfo**

Image information. At least one image must be provided.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| small | Small image. | No | Image | / |
| medium | Medium image. | No | Image | / |
| large | Large image. | No | Image | / |

#### **3.10 Image**

Single image information.

| Parameter | Description | Mandatory | Type | Value Range |
| --- | --- | --- | --- | --- |
| url | Image URL, which must be in HTTPS format. | Yes | string | Maximum length: 512 characters |
| widthPixels | Image width, in pixels. | Yes | long | Minimum value: 1. Maximum value: 16384 |
| heightPixels | Image height, in pixels. | Yes | long | Minimum value: 1. Maximum value: 16384 |

#### **3.11 LogisticsMultiLangugeInfo**

Single image information.

| Parameter | Description | Mandatory/Optional (M/O) | Type | Value |
| --- | --- | --- | --- | --- |
| locale | Language information, for example, zh_CN. | M | string | / |
| operateDescription | Operation type in the latest message, for example, package collected. | O | string | / |
| operateMessage | Details of the latest delivery status, for example, "Courier XXX from the XX company has collected the package." | O | string | / |
| messageAlert | Description of the latest delivery status. | O | string | / |

#### **3.12 ProductMultiLanguageInfo**

Single image information.

| Parameter | Description | Mandatory/Optional (M/O) | Type | Value |
| --- | --- | --- | --- | --- |
| locale | Language information, for example, zh_CN. | M | string | / |
| productName | Product name. | O | string | Maximum length: 50 |

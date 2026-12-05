---
title: "Coupon Distribution Event Callback Notification"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-api-common-promotion-service-merc-coup-ucoup-callback-distribute
fileName: payment-api-common-promotion-service-merc-coup-ucoup-callback-distribute
lang: en
section: "Guides and API references > API references > Application Services > Payment Kit > REST API > Common APIs > Operations Tools > Merchant Coupons > User Coupons"
updated: "2026-12-02 11:55:21"
---
# Coupon Distribution Event Callback Notification

#### Function

Sends coupon distribution event notifications to your server from the Payment Kit server.

#### Prototype

- **Protocol:** HTTPS POST
- **Direction:** Payment Kit server -> Your server
- **URL:** passed in when the API is called for creating a coupon batch
- **Data format:**
  Request: Content-Type: application/json
  Response: Content-Type: application/json

#### Request Parameters

**Request Header**

| Parameter | Mandatory | Type | Description |
| --- | --- | --- | --- |
| Content-Type | Yes | String | The value is **application/json; charset=UTF-8**. |
| PayMercAuth | Yes | String | The value is a JSON string of [PayMercAuth](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-model#paymercauth). |

**Request Body**

| Parameter | Mandatory | Type | Description |
| --- | --- | --- | --- |
| callbackId | Yes | String | Unique ID of a callback notification. |
| callbackTime | Yes | String | Time when a callback notification is created, which is in the RFC 3339 format. The value is in the format of yyyy-MM-DDTHH:mm:ss+TIMEZONE, where, yyyy-MM-DD indicates the year, month, and day, **T** indicates the start of the time element, HH:mm:ss indicates the hour, minute, and second, and TIMEZONE indicates the time zone (for example, **+08:00** indicates GMT+8 (Beijing time), which is 8 hours ahead of UTC). For example, **2015-05-20T13:29:35+08:00** indicates 13:29:35 on May 20, 2015 (Beijing time). |
| dataType | Yes | String | Data encryption type. - **encrypt**: encrypted - **plain**: plaintext |
| sign | Yes | String | Signature of the callback notification result. All fields except the **sign** field are involved in signing. |
| signType | Yes | String | Signature type. Algorithm used to generate the signature string. Currently, the SM2 algorithm is used. |
| certNo | No | String | Certificate number used for signing. |
| eventType | Yes | String | Event type of the notification. The value is **COUPON.SEND** for a coupon distribution notification. |
| openId | No | String | Unique user ID. |
| unionId | No | String | Unique ID of a user under the same open platform account. When the developer account is invalid, this parameter is left empty. |
| sendEntrance | Yes | String | Where merchant coupons are distributed. - **PLATFORM_PUSH**: promoted through the platform - **MERC_SELF_CHANNEL**: promoted through the merchant channel (app/atomic service) |
| senderMerchant | Yes | String | ID of the merchant distributing the coupon. |
| coupons | Yes | List<[CouponNotice](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-model#couponnotice)> | Additional information about the notification, in JSON format. |

#### **Request Example**

```
POST /opengw/merc/v1/transactions/result HTTP/1.1
Content-Type: application/json;charset=UTF-8
{
  "callbackId": "f2eff0509b864125bc3ea54852608***",
  "callbackTime": "2023-03-29T09:52:37+08:00",
  "dataType": "plain",
  "sign": "MEYCIQD8RlHJ9tGmc2tass32BgGgRbV5m********************2KxxldbJA2GYpU7nDIJCYHcZpBY1ffr21wgjQ2l",
  "signType": "SM2",
  "certNo": "10132120***",
  "eventType": "COUPON.SEND",
  "openId": "A245DO***",
  "sendEntrance": "PLATFORM_PUSH",
  "senderMerchant": "516008511***",
  "coupons": [
    {
      "batchNo": "1230223100516008511858780***",
      "couponCodes": ["4b60ab60c777432296e787000***"],
      "receiveTime": "2024-03-28T17:50:12.000+0800"
    }
  ]
}
```

#### Response Parameters

**Response Header**

| Parameter | Mandatory | Type | Description |
| --- | --- | --- | --- |
| Content-Type | Yes | String | The value is **application/json; charset=UTF-8**. |

**Response Body**

| Parameter | Mandatory | Type | Description |
| --- | --- | --- | --- |
| resultCode | No | String | Huawei Pay parses the response of the **application/json** type. The value **000000** indicates success. If the return value format is invalid or the return value is not **000000**, the callback fails. |
| resultDesc | No | String | Result description. |

#### **Response Example**

```
HTTP/1.1 200 OK
Content-Type: application/json; charset=UTF-8
{
    "resultCode": "000000",
    "resultDesc": "Success."
}
```

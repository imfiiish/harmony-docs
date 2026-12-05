---
title: "Querying Details About a Coupon of a User"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-api-common-promotion-service-merc-coup-ucoup-query-one
fileName: payment-api-common-promotion-service-merc-coup-ucoup-query-one
lang: en
section: "Guides and API references > API references > Application Services > Payment Kit > REST API > Common APIs > Operations Tools > Merchant Coupons > User Coupons"
updated: "2026-12-02 11:55:21"
---
# Querying Details About a Coupon of a User

#### Function

Allows a merchant to query details about a merchant coupon in **Cards** of a user.

#### Prototype

- **Protocol:** HTTPS GET
- **Direction:** Your server -> Huawei Pay server
- **URL:** https://petalpay-developer.cloud.huawei.com.cn/api/merchantgrow/v1/merchantcoupon/coupondetail/query/appid/{appId}/user/{openId}/batchno/{batchNo}/coupon/{couponCode}
- **Data format:**
  Request: Content-Type: application/json
  Response: Content-Type: application/json

#### Request Parameters

**Request Header**

| Parameter | Mandatory | Type | Description |
| --- | --- | --- | --- |
| Content-Type | Yes | String | The value is **application/json; charset=UTF-8**. |
| PayMercAuth | Yes | String | The value is a JSON string of [PayMercAuth](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-model#paymercauth). |

**Request Path**

| Parameter | Mandatory | Type | Description |
| --- | --- | --- | --- |
| appId | Yes | String | App ID bound to the ID of the merchant calling the API. The value contains 1 to 32 characters. |
| openId | Yes | String | OpenID of a user. The value contains 1 to 256 characters. |
| batchNo | Yes | String | Batch number. The value contains 1 to 40 characters. |
| couponCode | Yes | String | Code of the coupon to be queried. The value contains 1 to 32 characters. |

#### **Request Example**

```
GET /api/merchantgrow/v1/merchantcoupon/coupondetail/query/appid/{appId}/user/{openId}/batchno/{batchNo}/coupon/{couponCode}  HTTP/1.1
PayMercAuth: {"callerId":"10132120***","traceId":"202305151026422776499","time":1684117602555,"authId":"120291744647139***","headerSign":"u+H1Oe3fXV9mGCES89XA7tSjp8+TELYgG4bKyECwrVGwwExHtdWTnKc4WvEpfjLzpzKE2/+KYaq1j*********************XSeR8r6X46b7491N1jKg/lOG7eAFfwjEWJu5JyvY5KunSeE6DiKs=","bodySign":"yWDtXOBqDoItPgHmF57L6U5G7F/LhsILChu8YSpVV0HwRQCzdGAz53wDkCRLiAEVGDDu6E6KxPAHE0TIkTxHMcUWx*********************szpiRT2aQDaqLGaxvta6J5UxIUmAp+wGdV/juGEvQ="}
Content-Type: application/json
```

#### Response Parameters

**Response Header**

| Parameter | Mandatory | Type | Description |
| --- | --- | --- | --- |
| Content-Type | Yes | String | The value is **application/json; charset=UTF-8**. |

**Response Body**

| Parameter | Mandatory | Type | Description |
| --- | --- | --- | --- |
| resultCode | Yes | String | Return code. **000000** indicates success, and other values indicate exceptions. For details, see [Result Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-error-code-rest#common-result-codes). |
| resultDesc | Yes | String | Result description. |
| subCode | No | String | Service result code. |
| subDesc | No | String | Service result description. |
| sign | Yes | String | Signature information. All fields except **sign** are involved in signing. |
| signType | No | String | Signature type. Algorithm used to generate the signature string. Currently, the SM2 algorithm is used. |
| certNo | No | String | Certificate number used for signing. |
| couponInfo | No | [CouponInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-model#couponinfo) | Coupon information displayed to users. |

#### **Response Example**

```
HTTP/1.1 200 OK
Content-Type: application/json; charset=UTF-8
{
  "couponInfo": {
    "couponCode": "AADFWERWEQRWER",
    "batchNo": "PV1202404110850271397151413900974***",
    "batchName": "National Day coupon 14",
    "belongMerchant": "101631000***",
    "comment": "Used in promotion",
    "goodsName": "Product 1, Product 2, Product 3",
    "couponType": "EXCHANGE",
    "couponState": "SENDED",
    "displayInfo": {
      "backgroundColor": "#483D8B",
      "couponTitle": "National Day coupon 14",
      "description": "National Day promotion",
      "jumpUrl": "https://www.232.com",
      "diversionName": "example-phoneName",
      "merchantLogoUrl": "https://xxxxxx",
      "merchantName": "Dida Chuxing 2"
    },
    "couponUseRule": {
      "useMethod": [
        "FASTAPP"
      ],
      "useAppId": [
        "change1"
      ],
      "exchangeCoupon": {
        "exchangePrice": 100,
        "transactionMinimum": 100
      },
      "availableTime": {
        "beginTime": "2024-03-28T09:10:00.000+0800",
        "endTime": "2024-10-18T20:10:00.000+0800",
        "dayAfterReceive": 3,
        "availableWeek": {
          "weekDay": [
            1
          ],
          "dayTime": [
            {
              "beginTime": 3600,
              "endTime": 86394
            }
          ]
        },
        "irregularyTime": [
          {
            "beginTime": "2024-03-28T08:10:00.000+0800",
            "endTime": "2024-10-18T14:10:00.000+0800"
          },
          {
            "beginTime": "2024-03-29T08:10:00.000+0800",
            "endTime": "2024-10-19T01:10:00.000+0800"
          }
        ]
      },
      "fixedNormalCoupon": {
        "discountAmount": 5,
        "transactionMinimum": 100
      },
      "discountCoupon": {
        "discountPercent": 88,
        "transactionMinimum": 100
      }
    },
    "availableStartTime": "2024-04-11T17:23:38.900+0800",
    "expireTime": "2024-04-13T23:59:59.999+0800",
    "receiveTime": "2024-04-11T17:23:38.866+0800",
    "distributeRequestNo": "czl00120240411112***"
  },
  "resultCode": "000000",
  "sign": "MEQCIFWeGBD8KMhkqtNso2m72rKQKzdU********************rWbBQGKt8LWnqvEappqvZ7TxEkZPqRyhBNXA==",
  "resultDesc": "Success."
}
```

#### Result Codes

For error codes of **resultCode** other than **400000**, see [Common Result Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-error-code-rest#common-result-codes).

| **Return Code** | **Result Code** | **Description** | **Solution** |
| --- | --- | --- | --- |
| 400000 | UNKNOW_ERROR | Service temporarily unavailable. Try again later. | Try again later. |
| 400000 | INVALID_ARGUMENTS | Invalid parameter. | Check the request parameters. |
| 400000 | INVALID_MERC_NO | Invalid merchant number. | Check whether the input merchant number is correct. |
| 400000 | CHECK_MERC_STATUS | Failed to verify the merchant status. | Check whether the merchant status is normal. |
| 400000 | INVALID_APPID | App ID not bound to a merchant. | Check whether the app ID is correct and has been bound to a merchant number. |
| 400000 | INSUFFICIENT_PERMISSION | Insufficient merchant permission. | Check and configure the product permission on the merchant platform. |
| 400000 | CUST_NOT_EXIST | The user does not exist or has been deregistered. | Check whether the HUAWEI ID status is normal or has been deregistered. |
| 400000 | COUPON_NOT_EXIST | No related coupon found. | Check the coupon information of the user to confirm whether a coupon exists. |

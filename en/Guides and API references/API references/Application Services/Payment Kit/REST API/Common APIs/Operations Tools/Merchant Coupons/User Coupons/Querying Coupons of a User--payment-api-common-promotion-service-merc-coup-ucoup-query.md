---
title: "Querying Coupons of a User"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-api-common-promotion-service-merc-coup-ucoup-query
fileName: payment-api-common-promotion-service-merc-coup-ucoup-query
lang: en
section: "Guides and API references > API references > Application Services > Payment Kit > REST API > Common APIs > Operations Tools > Merchant Coupons > User Coupons"
updated: "2026-12-02 11:55:21"
---
# Querying Coupons of a User

#### Function

Allows a merchant to query all merchant coupons that meet the specified conditions in **Cards** of a user. The conditions include the ID of the merchant that created or distributed a batch of coupons, and the ID of the merchant that the batch belongs to.

#### Prototype

- **Protocol:** HTTPS GET
- **Direction:** Your server -> Payment Kit server
- **URL:** https://petalpay-developer.cloud.huawei.com.cn/api/merchantgrow/v1/merchantcoupon/coupon/query/user/{openid}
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
| openid | Yes | String | OpenID of a user in a specified app. |

**Request Query**

| Parameter | Mandatory | Type | Description |
| --- | --- | --- | --- |
| appid | Yes | String | [AppID](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/payment-binding-appid-to-merc) bound to the ID of the merchant calling the API. The value contains 1 to 32 characters. |
| batchNo | No | String | Batch number, which can be used for query. The value contains 1 to 40 characters. |
| couponState | No | String | Coupon status. The options are as follows: - **SENDED**: available - **USED**: used - **EXPIRED**: expired - **DEACTIVATED**: deactivated |
| creatorMerchant | No | String | ID of the merchant that created a batch of coupons. The value contains a maximum of 64 characters. This parameter is mandatory when the ID of the merchant (in the request header) calling this API is the same as the ID of the merchant creating the batch. |
| belongMerchant | No | String | ID of the merchant to which a batch belongs. The value contains a maximum of 64 characters. This parameter is mandatory when the ID of the merchant (in the request header) calling this API is the same as the ID of the merchant to which the batch belongs. |
| senderMerchant | No | String | ID of the merchant that distributes a batch of coupons. The value contains a maximum of 64 characters. This parameter is mandatory when the ID of the merchant (in the request header) calling this API is the same as the ID of the merchant distributing the batch. If a merchant entrusts another merchant to distribute coupons, enter the ID of the merchant distributing coupons. |
| offset | No | Integer | Page number. The minimum value is 0. |
| limit | No | Integer | Page size. The value ranges from 0 to 100. |

#### **Request Example**

```
GET /api/merchantgrow/v1/merchantcoupon/coupon/query/user/{openid}?appid=App00001&senderMerchant=10000822 HTTP/1.1
PayMercAuth: {"callerId":"10132120***","traceId":"202305151026422776499","time":1684117602555,"authId":"120291744647139***","headerSign":"u+H1Oe3fXV9mGCES89XA7tSjp8+TELYgG4bKyECwrVGwwExHtdWTnKc4WvEpfjLzpzKE2/+KYaq1j*********************xXSeR8r6X46b7491N1jKg/lOG7eAFfwjEWJu5JyvY5KunSeE6DiKs=","bodySign":"yWDtXOBqDoItPgHmF57L6U5G7F/LhsILChu8YSpVV0HwRQCzdGAz53wDkCRLiAEVGDDu6E6KxPAHE0TIkTxH*********************iUIFeaszpiRT2aQDaqLGaxvta6J5UxIUmAp+wGdV/juGEvQ="}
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
| total | Yes | Integer | Total number. |
| limit | Yes | Integer | Page size. |
| offset | Yes | Integer | Page number. |
| coupons | No | List<[CouponInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-model#couponinfo)> | Coupon information displayed to users, which does not contain details (in rich text format) about the coupon. |

#### **Response Example**

```
HTTP/1.1 200 OK
Content-Type: application/json; charset=UTF-8
{
  "total": 1,
  "offset": 0,
  "coupons": [
    {
      "couponCode": "4b60ab60c777432296e786000***",
      "batchNo": "PV1202403271001111386315379604744***",
      "batchName": "National Day coupon 002",
      "belongMerchant": "10000***",
      "comment": "Used in promotion",
      "goodsName": "Product 1, Product 2, Product 3",
      "couponType": "NORMAL",
      "couponState": "EXPIRED",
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
          "beginTime": "2024-03-27T09:10:00.000+0800",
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
              "beginTime": "2024-03-27T08:10:00.000+0800",
              "endTime": "2024-10-18T14:10:00.000+0800"
            },
            {
              "beginTime": "2024-03-27T08:10:00.000+0800",
              "endTime": "2024-10-19T01:10:00.000+0800"
            }
          ],
          "waitDaysAfterReceive": 0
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
      "availableStartTime": "2024-03-28T00:00:00.000+0800",
      "expireTime": "2024-03-31T00:00:00.000+0800",
      "receiveTime": "2024-03-28T15:25:52.312+0800",
      "distributeRequestNo": "REQ000038"
    }
  ],
  "resultCode": "000000",
  "limit": 20,
  "sign": "MEQCIBfoWTBs1OGAj7cmAgiXRINvtx5********************xKGIJjd1PdhvFXG3U7Gn43wX0WzvB4g2Ww+dUKNw==",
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
| 400000 | CUST_NOT_EXIST | The user does not exist or has been deregistered. | Check whether the HUAWEI ID status is normal or it has been deregistered. |

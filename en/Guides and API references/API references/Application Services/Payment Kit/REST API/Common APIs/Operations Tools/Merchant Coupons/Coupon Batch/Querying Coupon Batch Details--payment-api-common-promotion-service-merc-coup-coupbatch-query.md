---
title: "Querying Coupon Batch Details"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-api-common-promotion-service-merc-coup-coupbatch-query
fileName: payment-api-common-promotion-service-merc-coup-coupbatch-query
lang: en
section: "Guides and API references > API references > Application Services > Payment Kit > REST API > Common APIs > Operations Tools > Merchant Coupons > Coupon Batch"
updated: "2026-12-02 11:55:21"
---
# Querying Coupon Batch Details

#### Function

Allows a merchant to query details about a batch of created merchant coupons.

#### Prototype

- **Protocol:** HTTPS GET
- **Direction:** Your server -> Payment Kit server
- **URL:** https://petalpay-developer.cloud.huawei.com.cn/api/merchantgrow/v1/merchantcoupon/couponbatch/querydetail/{batchNo}
- **Data format**:
  Request: Content-Type: application/json
  Response: Content-Type: application/json

#### Request Parameters

**Request Header**

| Parameter | Mandatory | Type | Description |
| --- | --- | --- | --- |
| Content-Type | Yes | String | The value is **application/json;charset=UTF-8**. |
| PayMercAuth | Yes | String | The value is a JSON string of [PayMercAuth](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-model#paymercauth). |

**Request Path**

| Parameter | Mandatory | Type | Description |
| --- | --- | --- | --- |
| batchNo | Yes | String | Batch number. |

#### **Request Example**

```
GET /api/merchantgrow/v1/merchantcoupon/couponbatch/querydetail/PV1202602041321081878538742919089024 HTTP/1.1
PayMercAuth: {"callerId":"10132120***","traceId":"202305151026422776499","time":1684117602555,"authId":"120291744647139***","headerSign":"u+H1Oe3fXV9mGCES89XA7tSjp8+TELYgG4bKyECwrVGwwExHtdWTnKc4WvEpfjLzpzKE2/+*********************cN9QrxXSeR8r6X46b7491N1jKg/lOG7eAFfwjEWJu5JyvY5KunSeE6DiKs=","bodySign":"yWDtXOBqDoItPgHmF57L6U5G7F/LhsILChu8YSpVV0HwRQCzdGAz53wDkCRLiAEVGDDu6E6KxPAHE0TIkTxH*********************sPj10iUIFeaszpiRT2aQDaqLGaxvta6J5UxIUmAp+wGdV/juGEvQ="}
Content-Type: application/json
```

#### Response Parameters

**Response Header**

| Parameter | Mandatory | Type | Description |
| --- | --- | --- | --- |
| Content-Type | Yes | String | The value is **application/json;charset=UTF-8**. |

**Response Body**

| Parameter | Mandatory | Type | Description |
| --- | --- | --- | --- |
| resultCode | Yes | String | Return code. **000000** indicates success, and other values indicate exceptions. For details, see [Result Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-error-code-rest#common-result-codes). |
| resultDesc | Yes | String | Result description. |
| subCode | No | String | Service result code. |
| subDesc | No | String | Service result description. |
| sign | Yes | String | Signature information. All fields except **sign** are involved in signing. |
| signType | No | String | Signature type. Algorithm used to generate the signature string. Currently, the SM2 algorithm is used. |
| batchInfo | No | [CouponBatchDetailExtInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-model#couponbatchdetailextinfo) | Coupon batch query response. |

#### **Response Example**

```
HTTP/1.1 200 OK
Content-Type: application/json; charset=UTF-8
{
    "resultCode": "000000",
    "resultDesc": "Success.",
    "batchInfo": {
        "batchName": "A coupon of CNYXX for domestic air tickets",
        "belongMerchant": "101631000030",
        "comment": "A cash-off coupon of CNYXX for domestic air tickets with a total price over CNYXX",
        "goodsName": "Air ticket",
        "couponType": "NORMAL",
        "couponUseRule": {
            "useMethod": [
                "FASTAPP"
            ],
            "useAppId": [
                "change1",
                "change2"
            ],
            "exchangeCoupon": {
                "exchangePrice": 100,
                "transactionMinimum": 100
            },
            "availableTime": {
                "beginTime": "2026-02-04T17:50:12.000+0800",
                "endTime": "2026-05-28T17:50:12.000+0800",
                "dayAfterReceive": 10,
                "irregularyTime": []
            },
            "fixedNormalCoupon": {
                "discountAmount": 100,
                "transactionMinimum": 100
            },
            "discountCoupon": {
                "discountPercent": 86,
                "transactionMinimum": 100
            }
        },
        "couponSendRule": {
            "preventApiAbuse": false,
            "maxCoupons": 0,
            "sendEntrance": "PLATFORM_PUSH",
            "maxCouponsPerUser": 2,
            "naturalPersonLimit": false
        },
        "displayInfo": {
            "backgroundColor": "#483D8D",
            "couponTitle": "August 1 Coupon Change 2",
            "description": "xxxChange2",
            "jumpUrl": "https://xxxChange2",
            "nextJumpUrl": "https://xxxChange2",
            "diversionName": "xxxChange2",
            "merchantLogoUrl": "https://XXX/ab3OXLUtwRO.png",
            "merchantName": "XX Company"
        },
        "couponCodeMode": "MERCHANT_UPLOAD",
        "notifyConfig": {
            "notifyAppId": "wx23232232323Change3",
            "notifyUrl": "https://www.123.comChange3"
        },
        "batchStatus": "DEACTIVATED",
        "batchNo": "PV1202602041321081878538742919089***",
        "couponCodeCount": {
            "totalCount": 0,
            "availableCount": 0
        },
        "sendCountInfo": {
            "totalSendNum": 0,
            "totalSendAmount": 0,
            "todaySendNum": 0,
            "todaySendAmount": 0
        }
    }
}
```

#### Result Codes

For error codes of **resultCode** other than **400000**, see [Common Result Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-error-code-rest#common-result-codes).

| **Return Code** | **Result Code** | **Description** | **Solution** |
| --- | --- | --- | --- |
| 400000 | UNKNOW_ERROR | Service temporarily unavailable. Try again later. | Try again later. |
| 400000 | INVALID_ARGUMENTS | Invalid parameter. | Check the request parameters. |
| 400000 | INVALID_MERC_NO | Invalid merchant ID. | Check whether the input merchant ID is correct. |
| 400000 | CHECK_MERC_STATUS | Failed to verify the merchant status. | Check whether the merchant status is normal. |
| 400000 | INVALID_APPID | App ID not bound to a merchant. | Check whether the app ID is correct and has been bound to a merchant ID. |
| 400000 | INSUFFICIENT_PERMISSION | Insufficient merchant permission. | Check and configure the product permission on the merchant platform. |
| 400000 | COUPON_INCORRECT_MERCHANT_RELATION | The merchant creating a batch of coupons is not related to the merchant to which the batch belongs. | Check whether the merchant creating a batch of coupons is related to the merchant to which the batch belongs. |
| 400000 | COUPON_INVALID_NOTIFY_URL | The callback address can only be in HTTPS format. | Check whether the callback URL is an HTTPS address. |

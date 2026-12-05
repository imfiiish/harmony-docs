---
title: "Querying the Callback Notification URL"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-api-common-promotion-service-merc-coup-coupbatch-callbackurl-select
fileName: payment-api-common-promotion-service-merc-coup-coupbatch-callbackurl-select
lang: en
section: "Guides and API references > API references > Application Services > Payment Kit > REST API > Common APIs > Operations Tools > Merchant Coupons > Coupon Batch"
updated: "2026-12-02 11:55:21"
---
# Querying the Callback Notification URL

#### Function

Allows a merchant to query the configuration of the callback notification URL.

#### Prototype

- **Protocol:** HTTPS GET
- **Direction:** Your server -> Payment Kit server
- **URL:** [https://petalpay-developer.cloud.huawei.com.cn/api/merchantgrow/v1/merchantcoupon/callback/address/query](https://petalpay-developer.cloud.huawei.com.cn/api/merchantgrow/v1/merchantcoupon/callback/address/query)
- **Data format:**
  Request: Content-Type: application/json
  Response: Content-Type: application/json

#### Request Parameters

**Request Header**

| Parameter | Mandatory | Type | Description |
| --- | --- | --- | --- |
| Content-Type | Yes | String | The value is **application/json; charset=UTF-8**. |
| PayMercAuth | Yes | String | The value is a JSON string of [PayMercAuth](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-model#paymercauth). |

**Request Query**

| Parameter | Mandatory | Type | Description |
| --- | --- | --- | --- |
| mercNo | No | String | Merchant number. The value contains a maximum of 64 characters. This parameter is optional and reserved. If this parameter is set, the value must be the same as the authentication merchant number. |

#### **Request Example**

```
GET /api/merchantgrow/v1/merchantcoupon/callback/address/query?mercNo=10132120*** HTTP/1.1
PayMercAuth: {"callerId":"10132120***","traceId":"202305151026422776499","time":1684117602555,"authId":"120291744647139***","headerSign":"u+H1Oe3fXV9mGCES89XA7tSjp8+TELYgG4bKyECwrVGwwExHtdWTnKc4WvEpfjLzpzKE2/+KYaq1jDH/+Vm*********************eR8r6X46b7491N1jKg/lOG7eAFfwjEWJu5JyvY5KunSeE6DiKs=","bodySign":"yWDtXOBqDoItPgHmF57L6U5G7F/LhsILChu8YSpVV0HwRQCzdGAz53wDkCRLiAEVGDDu6E6KxPAHE0TIkTxHMcUWx7N6405QrcBi*********************zpiRT2aQDaqLGaxvta6J5UxIUmAp+wGdV/juGEvQ="}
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
| notifyUrl | No | String | URL for receiving event notifications, which is used to receive the coupon issuing result when Huawei mobile data is used as the coupon. If this parameter is not set, no notification will be sent. |

#### **Response Example**

```
HTTP/1.1 200 OK
Content-Type: application/json; charset=UTF-8
{
    "resultCode": "000000",
    "resultDesc": "Success.",
    "sign":"MEQCIEIWzdpziRyTi8vhwWHFuDdxf********************jer0YAMabeCgTDG77e+2XJItvq/ZkIcCN5/B20pQ==",
    "notifyUrl": "https://xxxx.xxxx.xxxx/test/path"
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

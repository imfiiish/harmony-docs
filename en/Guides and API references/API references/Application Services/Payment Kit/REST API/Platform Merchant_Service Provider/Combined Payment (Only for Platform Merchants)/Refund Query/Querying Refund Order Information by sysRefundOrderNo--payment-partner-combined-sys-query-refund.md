---
title: "Querying Refund Order Information by sysRefundOrderNo"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-partner-combined-sys-query-refund
fileName: payment-partner-combined-sys-query-refund
lang: en
section: "Guides and API references > API references > Application Services > Payment Kit > REST API > Platform Merchant/Service Provider > Combined Payment (Only for Platform Merchants) > Refund Query"
updated: "2026-12-02 11:55:20"
---
# Querying Refund Order Information by sysRefundOrderNo

#### Function

Queries details about a refund order.

**Note:**

If the value of **resultCode** is **000000**, the refund order is successfully queried, but the refund status needs to be determined based on **refundOrderStatus**.

Refund order status.

- **REFUND_CHL_PROC**: processing
- **REFUND_SUCCESS**: successful
- **REFUND_FAILED**: failed

#### Scenario

This API queries refund orders in Huawei Pay, such as the status of a specific refund.

#### Prototype

- **Protocol:** HTTPS GET
- **Direction:** Your server -> Huawei Pay server
- **URL:** https://petalpay-developer.cloud.huawei.com.cn/api/v1/partner/aggr/transactions/refunds/orders/{sysRefundOrderNo}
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
| sysRefundOrderNo | Yes | String | Refund order number in the Huawei Pay system. |

#### Request Example

```
GET /api/v1/partner/aggr/transactions/refunds/orders/{sysRefundOrderNo} HTTP/1.1
Content-Type: application/json;charset=UTF-8
PayMercAuth: {"callerId":"10132120***","traceId":"202305151501075707669","time":1684134067480,"authId":"120291744647139***","headerSign":"p9e6EvvWnVW/QfTA41SgWba4MmRjn5kNUY+9******************75/UrhP0aBflpW1J8Sf8VUt6orCWk=","bodySign":"haZnDZSsB/ed+BBnXhv5lPKRtHqNULIexgpED858FUX********************3r87J20AgH8JJ+7uNwoEYO3lps="}
```

#### Response Parameters

**Response Header**

| Parameter | Mandatory | Type | Description |
| --- | --- | --- | --- |
| Content-Type | Yes | String | The value is **application/json; charset=UTF-8**. |

**Response Body**

| Parameter | Mandatory | Type | Description |
| --- | --- | --- | --- |
| resultCode | Yes | String | Result code. The value **000000** indicates success, and other values indicate failure. |
| resultDesc | Yes | String | Result description. |
| subCode | No | String | Service result code. |
| subDesc | No | String | Service result description. |
| sign | Yes | String | Signature, which is used to perform anti-tamper verification on response packets. |
| sysRefundOrderNo | No | String | Refund order number in the Huawei Pay system. |
| mercRefundOrderNo | No | String | Merchant refund order number. The value contains a maximum of 64 characters. |
| refundOrderStatus | Yes | String | Refund order status. - **REFUND_CHL_PROC**: processing - **REFUND_SUCCESS**: successful - **REFUND_FAILED**: failed |
| finishTime | No | String | Refund completion time, in UTC format (yyyy-MM-dd'T'HH:mm:ss.SSSZ). |
| promotionRefundAmount | No | Long | Promotion refund amount, in cents. |
| refundAmount | No | Long | Total refund amount. Refund amount for an order, in cents. The value cannot be greater than the order amount. **Note:** If promotion coupons are used in a forward transaction, the refund amount includes the coupon amount. Huawei Pay determines the refund proportions of the coupon amount and the amount paid by the buyer based on the business rules. Refund is made according to the proportion by default. If this parameter is not specified, the value of **payerRefundAmount** is used by default. |
| mLong | No | Long | Amount refunded to the payer, in cents. |
| currency | No | String | Transaction currency. The value contains a maximum of 3 characters. The default value is **CNY**. Currently, only this currency is supported. |
| payload | No | String | Reserved information. If this parameter is passed in a merchant request, it will be returned as-is. |

#### Response Example

```
HTTP/1.1 200 OK
Content-Type: application/json; charset=UTF-8
{
  "resultCode": "000000",
  "resultDesc": "Success.",
  "sign": "MEUCIQCEA/HVCjAFReiy59wGUp0zQ********************XbPCQAvFhpv1XIIxmlIIv2zaKH3e6YfxkL94=",
  "sysRefundOrderNo": "12407030900270084914518***",
  "mercRefundOrderNo": "czl0012024070914***",
  "refundOrderStatus": "REFUND_SUCCESS",
  "finishTime": "2023-05-15T14:42:09.000+0800",
  "promotionRefundAmount": 0,
  "refundAmount": 2,
  "payerRefundAmount": 2,
  "currency": "CNY",
  "payload": "example-payload"
}
```

#### Result Codes

For error codes of **resultCode** other than **400000**, see [Common Result Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-error-code-rest#common-result-codes).

| **Return Code** | **Result Code** | **Description** | **Solution** |
| --- | --- | --- | --- |
| 400000 | UNKNOW_ERROR | Service temporarily unavailable. Try again later. | Try again later. |
| 400000 | INVALID_ARGUMENTS | Invalid parameter. | Check the request parameters. |
| 400000 | PAY_ORDER_NOT_EXIST | The payment order number does not exist. | Check whether the input order number is correct. |
| 400000 | MERC_ORDER_NOT_EXIST | The merchant order number does not exist. | Check whether the input order number is correct. |
| 400000 | INVALID_MERCNO | Invalid merchant number. | Check whether the input merchant number is correct. |
| 400000 | CHECK_ORDER_STATUS | Order status error. | Check whether this is a duplicate order submission. |

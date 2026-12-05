---
title: "Querying the Order Status for a Consumable, Non-consumable, or Non-renewable Subscription"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-query-order-status
fileName: iap-query-order-status
lang: en
section: "Guides and API references > API references > Application Services > IAP Kit > REST APIs"
updated: "2026-12-02 11:55:03"
---
# Querying the Order Status for a Consumable, Non-consumable, or Non-renewable Subscription

#### Function

Queries the latest status of a consumable, non-consumable, or non-renewable subscription order.

#### Scenario

After receiving a key event notification from the IAP server, your app server calls this API to obtain the latest status of a consumable, non-consumable, or non-renewable subscription order.

#### Prototype

- **Protocol:** HTTPS POST
- **Direction:** Your server -> IAP server
- **API URL**: {rootUrl}/order/harmony/v1/application/order/status/query
  Note: The value of **rootUrl** varies depending on the site. For details, please refer to [Site Information](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-rest-common-statement#site-information).
- **Data format:**
  Request: Content-Type: application/json; charset=UTF-8
  Response: Content-Type: application/json; charset=UTF-8

#### Request Parameters

#### Request Header

| Parameter | Mandatory | Type | Description |
| --- | --- | --- | --- |
| Content-Type | Yes | String | Content type. The value is **application/json;charset=UTF-8**. |
| Authorization | Yes | String | Authentication information. JWT is used for authentication. For details, please refer to [Authorization Description](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-jwt-description#authorization-description). |

#### Request Body

| Parameter | Mandatory | Type | Description |
| --- | --- | --- | --- |
| purchaseOrderId | Yes | String | Order ID of a purchase. The value contains a maximum of 256 characters. |
| purchaseToken | Yes | String | Purchase token of a product, which you can obtain from the information returned after a purchase or an order query. The value contains a maximum of 256 characters. |

#### Request Example

For more detailed sample code or sample code in other programming languages, see [IAP Kit-Sample-ServerDemo](https://gitcode.com/HarmonyOS_Samples/iapkit-sample-serverdemo).

```
POST /order/harmony/v1/application/order/status/query
Content-Type: application/json;charset=UTF-8
Authorization: Bearer ***.***.***
Accept: application/json
{
  "purchaseToken": "***.*.***",
  "purchaseOrderId": "***.***"
}
```

#### Response Parameters

#### Response Header

| Parameter | Mandatory | Type | Description |
| --- | --- | --- | --- |
| Content-Type | Yes | String | Content type. The value is **application/json;charset=UTF-8**. |

#### Response Body

| Parameter | Mandatory | Type | Description |
| --- | --- | --- | --- |
| responseCode | Yes | String | Response code. **0**: success Other values: Failure. For details, please refer to [error codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-server-error-code). |
| responseMessage | No | String | Response description. |
| jwsPurchaseOrder | Yes | String | Order status information in JWS format. Follow the instructions in [Verifying the Signature in the Returned Result](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-verifying-signature) to decode and perform signature verification for the returned result to obtain order status information. For details, please refer to [PurchaseOrderPayload](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-server-data-model#purchaseorderpayload). |

#### Response Example

```
HTTP/1.1 200 OK
Content-Type: application/json;charset=UTF-8
{
  "responseCode": "0",
  "responseMessage": "success",
  "jwsPurchaseOrder": "***"
}
```

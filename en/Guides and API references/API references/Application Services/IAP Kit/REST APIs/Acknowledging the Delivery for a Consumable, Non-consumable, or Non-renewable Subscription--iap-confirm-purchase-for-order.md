---
title: "Acknowledging the Delivery for a Consumable, Non-consumable, or Non-renewable Subscription"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-confirm-purchase-for-order
fileName: iap-confirm-purchase-for-order
lang: en
section: "Guides and API references > API references > Application Services > IAP Kit > REST APIs"
updated: "2026-12-02 11:55:04"
---
# Acknowledging the Delivery for a Consumable, Non-consumable, or Non-renewable Subscription

#### Function

Notifies the IAP server that your server has delivered the product to the user.

#### Scenario

After receiving a key event notification from the IAP server, your server calls the API for [querying the order status for a consumable, non-consumable, or non-renewable subscription](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-query-order-status) to obtain the latest order status and then delivers the product based on the order status. For details, please refer to [Order Delivery Guarantee](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/iap-delivering-products#order-delivery-guarantee).

Each purchase order ID (**purchaseOrderId**) can be used for delivery only once. Do not attempt to deliver repeatedly.

#### Prototype

- **Protocol:** HTTPS POST
- **Direction:** Your server -> IAP server
- **API URL:** {rootUrl}/order/harmony/v1/application/purchase/shipped/confirm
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
POST /order/harmony/v1/application/purchase/shipped/confirm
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
| responseCode | Yes | String | Response code. **0**: success Other values: failure. For details, please refer to [error codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-server-error-code). |
| responseMessage | No | String | Response description. |

#### Response Example

```
HTTP/1.2 200 OK
Content-Type: application/json;charset=UTF-8
{
  "responseCode": "0",
  "responseMessage": "consume success"
}
```

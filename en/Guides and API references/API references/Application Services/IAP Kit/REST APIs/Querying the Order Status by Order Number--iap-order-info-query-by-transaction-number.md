---
title: "Querying the Order Status by Order Number"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-order-info-query-by-transaction-number
fileName: iap-order-info-query-by-transaction-number
lang: en
section: "Guides and API references > API references > Application Services > IAP Kit > REST APIs"
updated: "2026-12-02 11:55:07"
---
# Querying the Order Status by Order Number

#### Function

Queries the order status information based on an order number.

#### Scenario

When users have questions about an order, they can seek technical support from the developer using the order number. The developer can then use this API to query the corresponding order status information.

This API can be used to query only orders within one year.

This API does not support querying sandbox test orders.

#### Prototype

- **Protocol:** HTTPS POST
- **Direction:** Your server -> IAP server
- **API URL:** {rootUrl}/harmony/v1/application/order/lookup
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
| orderNo | Yes | String | Order number associated with a specific transaction. Users can find this number on their device by navigating to **Settings** > **HUAWEI ID** > **Payment and purchases** > **Purchase history** and viewing the details of the corresponding order. |

#### Request Example

```
POST /harmony/v1/application/order/lookup
Content-Type: application/json;charset=UTF-8
Authorization: Bearer ***.***.***
Accept: application/json
{
  "orderNo": "******"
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
| responseCode | Yes | String | Response code. **0**: success. Other values: Failure. For details, please refer to [error codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-server-error-code). |
| responseMessage | No | String | Response description. |
| orderStatus | Yes | Integer | Whether the order number in the request is valid. **1**: The order number is valid and the corresponding order exists. **0**: The order number is invalid. |
| jwsPurchaseOrder | No | String | Order status information in JWS format. Follow the instructions in [Verifying the Signature in the Returned Result](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-verifying-signature) to decode and perform signature verification for the returned result to obtain order status information. For details, please refer to [PurchaseOrderPayload](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-server-data-model#purchaseorderpayload). |

#### Response Example

```
HTTP/1.2 200 OK
Content-Type: application/json;charset=UTF-8
{
  "responseCode": "0",
  "responseMessage": "success",
  "orderStatus": 1,
  "jwsPurchaseOrder": "***"
}
```

---
title: "Querying the Purchase History of a User"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-order-info-query-by-order-history
fileName: iap-order-info-query-by-order-history
lang: en
section: "Guides and API references > API references > Application Services > IAP Kit > REST APIs"
updated: "2026-12-02 11:55:07"
---
# Querying the Purchase History of a User

#### Function

Queries the purchase history of a user.

#### Scenario

You can call this API to query a user's purchase history to determine whether to display the promotional price to the user, whether the purchased product has been delivered, and more.

1. The purchase history for the past seven years can be queried.
2. The purchase history in the sandbox cannot be queried.

#### Prototype

- **Protocol:** HTTPS POST
- **Direction:** Your server -> IAP server
- **API URL:** {rootUrl}/harmony/v1/application/user/orders/query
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
| purchaseOrderId | Yes | String | ID of a purchase order to be queried. The value contains a maximum of 256 characters. |
| productType | No | Integer | Product type for which the purchase history is queried. The options are as follows: **0**: consumable. **1**: non-consumable. **2**: auto-renewable subscription. **3**: non-renewable subscription. |
| startTime | No | Long | Query start time. The value is a UTC timestamp in milliseconds. If **startTime** is not specified, its value is as follows: - If **endTime** is specified, **startTime** is **endTime** minus 365 days. - If **endTime** is not specified, **startTime** is the current time minus 365 days. |
| endTime | No | Long | Query end time. The value is a UTC timestamp in milliseconds. If **endTime** is not specified, its value is as follows: - If **startTime** is specified, **endTime** is **startTime** plus 365 days, but not earlier than the current time. - If **startTime** is not specified, **endTime** is the current time. **Note:** The time range (**endTime** - **startTime**) for any single query must not exceed 365 days. |
| productIdList | No | List<String> | Product ID for which the purchase history is queried. You can specify a maximum of 10 product IDs. |
| subGroupIdList | No | List<String> | Subscription group ID for which the purchase history is queried. You can specify a maximum of 10 subscription group IDs. |
| refunded | No | Boolean | Whether purchase records with refunds are queried. The options are as follows: - **true**: Query only purchase records with refunds. - **false**: Query only purchase records without refunds. |
| sort | No | String | Order in which purchase records are returned. The options are as follows: - **ASCENDING** (default): Purchase records are returned in ascending order of purchase time, and the earliest record is returned first. - **DESCENDING**: Purchase records are returned in descending order of purchase time, and the latest record is returned first. |
| continuationToken | No | String | Data location flag for a query in pagination mode. A maximum of 10 purchase records can be contained on each page. - This parameter is not required for the initial request. If a response includes a **continuationToken**, use the **continuationToken** in the next query to retrieve the next page of data. |

#### Request Example

```
POST /harmony/v1/application/user/orders/query
Content-Type: application/json;charset=UTF-8
Authorization: Bearer ***.***.***
Accept: application/json
{
  "purchaseOrderId": "******"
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
| responseCode | Yes | String | Response code. **0**: Succeeded. Other values: Failure. For details, please refer to [error codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-server-error-code). |
| responseMessage | No | String | Response description. |
| jwsPurchaseOrderList | No | List<String> | Array of order status information in JWS format. Follow the instructions in [Verifying the Signature in the Returned Result](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-verifying-signature) to decode and perform signature verification for the returned result to obtain order status information. For details, please refer to [PurchaseOrderPayload](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-server-data-model#purchaseorderpayload). |
| continuationToken | No | String | Data location flag for a query in pagination mode. If a **continuationToken** is returned, pass it in the next query to retrieve the next page of data. |

#### Response Example

```
HTTP/1.2 200 OK
Content-Type: application/json;charset=UTF-8
{
  "responseCode": "0",
  "jwsPurchaseOrderList": ["****","****","****","****"],
  "continuationToken": "***"
}
```

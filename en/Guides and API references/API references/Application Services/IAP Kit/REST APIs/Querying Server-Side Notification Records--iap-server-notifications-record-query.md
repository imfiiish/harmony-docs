---
title: "Querying Server-Side Notification Records"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-server-notifications-record-query
fileName: iap-server-notifications-record-query
lang: en
section: "Guides and API references > API references > Application Services > IAP Kit > REST APIs"
updated: "2026-12-02 11:55:07"
---
# Querying Server-Side Notification Records

#### Function

Queries server-side notification records.

#### Scenario

You can use this API to query server-side notification records, ensuring that no notifications are missed.

1. You can query notification records within the past 30 days.
2. Notification records in the sandbox cannot be queried.
3. Only one API call is allowed per second.

#### Prototype

- **Protocol:** HTTPS POST
- **Direction:** Your server -> IAP server
- **API URL:** {rootUrl}/harmony/v1/application/notifications/query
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
| startTime | Yes | Long | Start time of the query range. The value is a UTC timestamp, in milliseconds. **NOTE** - The start time cannot be later than the current time. - Only notification records from the last 30 days can be queried. |
| endTime | Yes | Long | End time of the query range. The value is a UTC timestamp, in milliseconds. - The end time cannot be later than the current time. - **endTime** must be later than **startTime**. |
| notificationType | No | String | Notification type. If not specified, all notification types will be queried. For details, please refer to [NotificationType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-key-event-notifications#notificationtype). |
| sendResult | No | Integer | Notification sending result. If not specified, both successful and failed records will be queried. **0**: successful. **1**: failed. |
| purchaseOrderIdList | No | List<String> | List of purchase order IDs. |
| continuationToken | No | String | Data location flag for a query in pagination mode. This parameter is not required for the initial request. If a response includes a **continuationToken**, use the **continuationToken** in the next query to retrieve the next page of data. |

#### Request Example

```
POST /harmony/v1/application/notifications/query
Content-Type: application/json;charset=UTF-8
Authorization: Bearer ***.***.***
Accept: application/json
{
  "startTime": 1751299200000,
  "endTime": 1751472000000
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
| notificationHistory | No | List<Object> | Notification record history. For details, please refer to [NotificationHistory](#notificationhistory). |
| continuationToken | No | String | Data location flag for a query in pagination mode. If a **continuationToken** is returned, pass it in the next query to retrieve the next page of data. |

#### NotificationHistory

| Parameter | Mandatory | Type | Description |
| --- | --- | --- | --- |
| jwsNotification | Yes | String | Notification content, which is a character string generated after **NotificationPayload** is signed. For details, please refer to [NotificationPayload](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-key-event-notifications#notificationpayload). Follow [the instructions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-verifying-signature) to verify the signature for the **NotificationPayload** message body through the JWS signature method. |
| sendResult | Yes | Integer | Notification sending result. **0**: successful. **1**: failed. |

#### Response Example

```
HTTP/1.2 200 OK
Content-Type: application/json;charset=UTF-8
{
  "responseCode": "0",
  "notificationHistory": [
    {
      "jwsNotification": "****",
      "sendResult": 0
    },
    {
      "jwsNotification": "****",
      "sendResult": 1
    }
  ],
  "continuationToken": "***"
}
```

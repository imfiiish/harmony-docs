---
title: "Receiving a Refund Request Notification"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-server-refund-receive-notify
fileName: iap-server-refund-receive-notify
lang: en
section: "Guides and API references > API references > Application Services > IAP Kit > REST APIs > Refund Request Notifications and Handling"
updated: "2026-12-02 11:55:09"
---
# Receiving a Refund Request Notification

#### Function

When a user applies for a refund, the IAP server calls this API to send a refund review notification to your app server.

#### Scenario

If you have [configured the notification receiving address](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/iap-set-necessary-parameters#configuring-the-address-for-receiving-ordersubscription-notifications) before applying for the IAP service in [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html) and set the notification service version to v3, the IAP server will call this API to notify the configured server when a user applies for a refund for a paid order.

If your app server returns a failure response (the HTTP status code in the response is not **200**), the IAP server will periodically resend the notification about the key event to your app server. It is recommended that your app server return a success response immediately after receiving the notification, to avoid constantly receiving messages from the IAP server.

To ensure the reliability of the resending mechanism, the number of notifications resent is likely to be more than expected.

Recommended logic for handling a key event notification:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4a/v3/aozI-UjuS5-JTxldit8jEg/en-us_image_0000002800272300.png?HW-CC-KV=V1&HW-CC-Date=20261205T130636Z&HW-CC-Expire=31536000000&HW-CC-Sign=19A9BABB9BBAA9D5C11309F97A0302FA48F595719E13F1C04B6B6F982417D350)

1. The IAP server sends a key event notification about a refund request.
2. Upon receiving the notification, the app server retrieves the user's refund request information from the notification and determines how to process the refund request.
3. The app server sends the refund review result to the IAP server.
4. If the refund request is approved, the IAP server will process the refund. Otherwise, the process ends.
5. After a successful refund, the IAP server will send a notification to the app server regarding the order refund or subscription revocation.

#### Constraints

It is recommended that you do not configure an IP address trustlist on your server to restrict Huawei egress IP addresses. Configuring an IP address trustlist is meaningless because it restricts business development without improving security, especially when a more secure JWS signature mechanism is available for the IAP service. You are accountable for any consequence in the case of your breach of this rule.

To receive key event notifications related to refunds, it is necessary to configure the address for receiving key event notifications in [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html). The address must support the HTTPS protocol and have a valid commercial certificate. For security purposes, the cipher must support at least one of ECDHE-RSA-AES128-GCM-SHA256, ECDHE-ECDSA-AES128-GCM-SHA256, ECDHE-RSA-AES256-GCM-SHA384, and ECDHE-ECDSA-AES256-GCM-SHA384. Otherwise, notification messages cannot be received properly.

Refund request event notifications are not supported for sandbox orders. After the user submits a refund request, the IAP service skips the refund review process and completes the refund directly. A refund success event notification (**NotificationSubtype**: **REFUND_TRANSACTION**) will then be sent to your server.

#### Prototype

- **Protocol:** HTTPS POST
- **Direction**: IAP server -> Your server
- **API URL:** configured when you apply for the IAP service
- **Data format:**
  Request: Content-Type: application/json; charset=UTF-8
  Response: Content-Type: application/json; charset=UTF-8

#### Request Parameters

#### Request Body

| Parameter | Mandatory | Type | Description |
| --- | --- | --- | --- |
| jwsNotification | Yes | String | Notification content, which is a character string generated after **NotificationPayload** is signed. For details, please refer to [NotificationPayload](#notificationpayload). Follow [the instructions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-verifying-signature) to verify the signature for the **NotificationPayload** message body through the JWS signature method. |

#### NotificationPayload

| Parameter | Mandatory | Type | Description |
| --- | --- | --- | --- |
| notificationType | Yes | String | Notification type. **REFUND_REQUEST**: refund review event notification. |
| notificationRequestId | Yes | String | Unique ID of a notification request. |
| notificationMetaData | Yes | Object | Notification metadata. For details, please refer to [NotificationMetaData](#notificationmetadata). |
| notificationVersion | Yes | String | Notification service version, which is set to **v3**. |
| signedTime | Yes | Long | Time when signing is performed. The value is a UTC timestamp, in milliseconds. |

#### NotificationMetaData

| Parameter | Mandatory | Type | Description |
| --- | --- | --- | --- |
| environment | Yes | String | Environment type. **NORMAL**: production environment. |
| applicationId | Yes | String | App ID. |
| packageName | Yes | String | App package name. |
| refundRequestData | Yes | [RefundRequestData](#refundrequestdata) | Refund request details. |

#### RefundRequestData

| Parameter | Mandatory | Type | Description |
| --- | --- | --- | --- |
| refundReason | Yes | String | Reason for a user's refund request. Valid values are as follows: - **LEGAL**: unauthorized purchase by a minor. - **UNINTENDED_PURCHASE**: accidental purchase or subscription. - **UNSATISFIED_WITH_PURCHASE**: purchased product not functioning properly. - **FULFILLMENT_ISSUE**: product not received. - **OTHER**: others. |
| applyAmount | Yes | Long | Requested refund amount, in fen (RMB). |
| currency | Yes | String | Currency. **CNY**: RMB |
| applyType | Yes | Integer | Request type. **1**: initial request. |
| refundBatchNo | Yes | String | Refund batch number. |
| refundOrders | Yes | List<[RefundOrder](#refundorder)> | Order IDs under a refund request. Multi-order refund requests are currently supported only within game apps. |

#### RefundOrder

| Parameter | Mandatory | Type | Description |
| --- | --- | --- | --- |
| purchaseOrderId | Yes | String | Order ID of a purchase. The value contains a maximum of 256 characters. |
| purchaseToken | Yes | String | Purchase token. The value contains a maximum of 256 characters. |
| payAmount | Yes | Long | Actual payment amount of an order, in fen (RMB). |

#### Request Example

```
POST /notify/address
Content-Type: application/json;charset=UTF-8
Accept: application/json
{
  "jwsNotification": "***"
}
```

NotificationPayload example (consumable/non-consumable)

```
{
  "notificationType": "REFUND_REQUEST",
  "notificationRequestId": "7f67e39aa72d1a55f36293047f9769c0aa47a467ffb110eaeeeb888def9f9713",
  "notificationMetaData": {
    "environment": "NORMAL",
    "applicationId": "***",
    "packageName": "***",
    "refundRequestData": {
      "refundReason": "UNINTENDED_PURCHASE",
      "applyAmount": 1,
      "applyType": 1,
      "refundBatchNo": "***",
      "currency": "CNY",
      "refundOrders": [
        {
          "purchaseOrderId": "***",
          "purchaseToken": "***",
          "payAmount": 1
        }
      ]
    }
  },
  "notificationVersion": "v3",
  "signedTime": 1741073978222
}
```

#### Response Parameters

The HTTP status code is used to identify whether the IAP server successfully sends a notification to your app server.

- If the notification is received successfully, your app server will need to give an HTTP 200 OK success status response to the IAP server.
- Upon a failure to receive the notification, your app server needs to send an HTTP 40X or HTTP 50X message to tell the IAP server to retry. Then, the IAP server will retry multiple times within a period of time.

#### Response Example

```
HTTP/1.2 200 OK
```

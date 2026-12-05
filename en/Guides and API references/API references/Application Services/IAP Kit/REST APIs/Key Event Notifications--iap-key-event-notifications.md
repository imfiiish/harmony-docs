---
title: "Key Event Notifications"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-key-event-notifications
fileName: iap-key-event-notifications
lang: en
section: "Guides and API references > API references > Application Services > IAP Kit > REST APIs"
updated: "2026-12-02 11:55:07"
---
# Key Event Notifications

If the order/subscription feature of IAP Kit is integrated, you are advised to [configure the notification receiving address](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/iap-set-necessary-parameters#configuring-the-address-for-receiving-ordersubscription-notifications) in [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html) to receive key event notifications from the IAP server. The notification service version can only be v3.

It is recommended that the address for receiving key event notifications be configured for all apps that provide consumables, non-consumables, auto-renewable subscriptions, and non-renewable subscriptions, in order to deliver better and more timely services for users. Besides, the address must be HTTPS-compliant and have a valid commercial certificate.

#### Function

After a user [purchases a consumable, non-consumable](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/iap-integrate-purchase), [auto-renewable subscription](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/iap-subscription-functions), or [non-renewable subscription](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/iap-integrate-nonrenewable), the IAP server calls this API to send key event notifications to your app server.

#### Scenario

If you have [configured the notification receiving address](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/iap-set-necessary-parameters#configuring-the-address-for-receiving-ordersubscription-notifications) before applying for the IAP service in [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html) and set the notification service version to v3, the IAP server will call this API to notify the configured server of some key events after a user purchases a consumable, non-consumable, auto-renewable subscription, or non-renewable subscription.

Key event notifications are sent for consumables/non-consumables/non-renewable subscriptions in the following scenarios:

- Payment successful.
- Refund successful.

Scenarios related to auto-renewable subscriptions are as follows:

- A user successfully purchases an auto-renewable subscription for the first time.
- An expired subscription is resumed automatically after a successful auto-renewal.
- A user proactively renews an expired subscription.
- A user switches from one auto-renewable subscription to another at the same level. If the two subscriptions have the same billing cycle, the new subscription will take effect immediately.
- A user switches from one auto-renewable subscription to another at the same level. If the two subscriptions have different billing cycles, the new subscription will take effect on the next billing date.
- A user switches from one auto-renewable subscription to another at a higher level. The new subscription takes effect immediately. The remaining balance of the original subscription will be converted into days for the new subscription, extending its validity period.
- A user switches from one auto-renewable subscription to another at a lower level. The new subscription will take effect on the next billing date.
- A user proactively cancels an auto-renewable subscription or your app cancels an auto-renewable subscription. In this scenario, the user can still access the services, but no more renewal will happen after this cycle ends.
- An auto-renewable subscription is successfully renewed.
- An expired auto-renewable subscription enters the account retention period.
- The scheduled renewal time of a subscription has been postponed.

If your app server returns a failure response (the HTTP status code in the response is not **200**), the IAP server will periodically resend the notification about the key event to your app server. It is recommended that your app server return a success response immediately after receiving the notification, to avoid constantly receiving messages from the IAP server.

To ensure the reliability of the resending mechanism, the number of notifications resent is likely to be more than expected.

Failed notifications in sandbox testing scenarios will not be retransmitted.

#### Suggestions on Handling Notifications of Key Events

1. When your app server receives a key event notification from the IAP server, it is recommended that your app server get the purchase token from the notification, request the IAP server to verify the token, get the latest status of the order or subscription associated with the token if the verification is successful, and finally determine whether to entitle the user to the requested product.
2. A key event notification is triggered when the order or subscription has a status change, and may be delayed due to network latency or other problems. As a result, the order or subscription status obtained according to the notification received by your app server may not be the latest order or subscription status on the IAP server, so it is recommended that your app server take the actual latest order or subscription status obtained from the IAP server, but not just receiving a notification, as the prerequisite for granting entitlements to the user.
3. After receiving a notification of the **DID_NEW_TRANSACTION** type, you are advised to process the service logic according to the flowchart below to deliver requested services.

Recommended logic for handling a key event notification:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fd/v3/xqvVmZ2kQtaMnt-M1EoyVA/en-us_image_0000002828672189.png?HW-CC-KV=V1&HW-CC-Date=20261205T130636Z&HW-CC-Expire=31536000000&HW-CC-Sign=9EB20F1E88E6F184C439DF9C662D52038170D5797078C74838B0D5C1A5AEAEFC)

1. The IAP server sends a key order or subscription event notification to your app server.
2. Your app server gets the purchase token from the received notification.
3. Call the [order status query](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-query-order-status) or [subscription status query](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-query-subscription-status) API provided by the IAP server to query the purchase data and its signature data.
4. The IAP server returns the purchase data and its signature data.
5. Your app server verifies the order or subscription status, and if the status is as expected, requested services will be offered. For consumables, non-consumables, and non-renewable subscriptions, call the [order status query](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-query-order-status) API to obtain the latest order status, and then call the [order delivery acknowledgement](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-confirm-purchase-for-order) API to deliver the product based on the order status. For auto-renewable subscriptions, determine whether to deliver the product based on the **status** field in **SubGroupStatusPayload** after the response of the [subscription status query](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-query-subscription-status) API is decoded using JWS. If the value of **status** is **1**, call the [subscription delivery acknowledgement](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-confirm-purchase-for-sub) API to deliver the product.
6. Your app server returns the notification handling result to the IAP server.

#### Constraints

Do not configure an IP address trustlist on your server to restrict Huawei egress IP addresses. Configuring an IP address trustlist is meaningless because it restricts business development without improving security, especially when a more secure JWS signature mechanism is available for the IAP service. You are accountable for any consequence in the case of your breach of this rule.

Before development, it is necessary to configure the address for receiving key event notifications in [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html). The address must support the HTTPS protocol and have a valid commercial certificate. For security purposes, the cipher must support at least one of ECDHE-RSA-AES128-GCM-SHA256, ECDHE-ECDSA-AES128-GCM-SHA256, ECDHE-RSA-AES256-GCM-SHA384, and ECDHE-ECDSA-AES256-GCM-SHA384. Otherwise, notification messages cannot be received properly.

Key event notifications from Huawei IAP are sent only through IPv4 links. Ensure that the callback URL supports IPv4-based access. If the callback URL supports only IPv6, notifications cannot be received normally.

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
| notificationType | Yes | String | Notification type. For details, please refer to [NotificationType](#notificationtype). |
| notificationSubtype | No | String | Notification subtype. For details, please refer to [NotificationSubtype](#notificationsubtype). More subtypes will be added in the future; therefore, a corresponding handling mechanism should be designed. |
| notificationRequestId | Yes | String | Unique ID of a notification request. |
| notificationMetaData | Yes | Object | Notification metadata. For details, please refer to [NotificationMetaData](#notificationmetadata). |
| notificationVersion | Yes | String | Notification service version, which is set to **v3**. |
| signedTime | Yes | Long | Time when signing is performed. The value is a UTC timestamp, in milliseconds. |

Parameters and values may be added for key event notifications of the server in follow-up versions. When processing notifications, you should retain compatibility to prevent program exceptions or interruptions caused by unexpected notification types.

#### NotificationType

| Value | Value Description |
| --- | --- |
| DID_NEW_TRANSACTION | The order has been purchased, the subscription has been purchased, or the subscription renewal is successful. |
| DID_CHANGE_RENEWAL_STATUS | The subscription status changes. |
| REVOKE | Consumable/non-consumable/non-renewable subscription: The order is refunded. Auto-renewable subscription: The subscription is revoked. |
| RENEWAL_TIME_MODIFIED | The subscription expiration time is adjusted. |
| EXPIRE | The subscription has expired. |
| TEST | Server-side notifications are tested. This type of notification is sent only when you call the API for [testing server-side notifications](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-server-notifications-test). There is no **notificationSubtype** in this scenario. |

#### NotificationSubtype

| Value | Value Description |
| --- | --- |
| INITIAL_BUY | The consumable/non-consumable/non-renewable subscription purchase is successful. The first purchase of an auto-renewable subscription is successful. Notification type: DID_NEW_TRANSACTION |
| DID_RENEW | The renewal is successful. Notification type: DID_NEW_TRANSACTION |
| RESTORE | A user proactively resumes a subscription, which can renew as expected. Notification type: DID_NEW_TRANSACTION |
| AUTO_RENEW_ENABLED | The auto-renewal function is enabled. Notification type: DID_CHANGE_RENEWAL_STATUS |
| AUTO_RENEW_DISABLED | The auto-renewal function is disabled. Notification type: DID_CHANGE_RENEWAL_STATUS |
| DOWNGRADE | A user chooses to switch to an auto-renewable new subscription at the same tier or at a lower tier, which will take effect on the next renewal date. Notification type: DID_CHANGE_RENEWAL_STATUS or DID_NEW_TRANSACTION |
| UPGRADE | A user chooses to switch to a new subscription at the same level or at a higher level, which takes effect immediately. Notification type: DID_NEW_TRANSACTION |
| REFUND_TRANSACTION | Consumable/non-consumable/non-renewable subscription: The order is refunded successfully. Auto-renewable subscription: If the order is refunded successfully and the subscription is revoked successfully, access to the subscribed services will be unavailable immediately. Notification type: REVOKE |
| BILLING_RETRY | An expired auto-renewable subscription enters the account retention period. Notification type: EXPIRE |
| PRICE_INCREASE | A user has agreed to a price increase. Notification type: DID_CHANGE_RENEWAL_STATUS |
| BILLING_RECOVERY | Subscription payment is successful after a retry. Notification type: DID_NEW_TRANSACTION |
| VOLUNTARY | The subscription expires after the user voluntarily unsubscribes from it. Notification type: EXPIRE |
| PRODUCT_NOT_FOR_SALE | The product does not exist. Notification type: EXPIRE |
| APPLICATION_DELETE_SUBSCRIPTION_HOSTING | If the subscription is revoked successfully, access to its services will be unavailable immediately. Notification type: REVOKE |
| RENEWAL_EXTENDED | The next subscription renewal date has been successfully postponed. Notification type: RENEWAL_TIME_MODIFIED |
| BILLING_RETRY_STOPPED | The billing retry period for subscription has ended. Notification type: EXPIRE |

#### NotificationMetaData

| Parameter | Mandatory | Type | Description |
| --- | --- | --- | --- |
| environment | Yes | String | Environment type. **NORMAL**: production environment. - **SANDBOX**: sandbox environment. |
| applicationId | Yes | String | App ID. |
| packageName | Yes | String | App package name. |
| type | Yes | Integer | Product type. **0**: consumable. **1**: non-consumable. **2**: auto-renewable subscription. **3**: non-renewable subscription. |
| currentProductId | No | String | ID of the latest valid subscription. This parameter is available only for auto-renewable subscriptions. |
| subGroupId | No | String | Subscription group ID. This parameter is available only for auto-renewable subscriptions. |
| subGroupGenerationId | No | String | Subscription group generation ID. - This ID remains unchanged when a user switches between different subscription products in the same group. - This ID will change when a user purchases a subscription again after the subscription expires and the [account hold period](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/iap-subscription-functions#account-hold-period) ends. |
| subscriptionId | No | String | Subscription ID. The ID will change when: - A user switches from a subscription to another. - When a user purchases a subscription again after the subscription expires and the [account hold period](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/iap-subscription-functions#account-hold-period) ends. |
| purchaseToken | Yes | String | Purchase token of a product, which you can obtain from the information returned after a purchase or a subscription query. The value contains a maximum of 256 characters. |
| purchaseOrderId | No | String | Order ID of a purchase. When **NotificationType** is set to **DID_CHANGE_RENEWAL_STATUS** and **NotificationSubtype** is set to **DOWNGRADE**, **purchaseOrderId** is not returned. The value contains a maximum of 256 characters. |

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
  "notificationType": "DID_NEW_TRANSACTION",
  "notificationSubtype": "INITIAL_BUY",
  "notificationRequestId": "7f67e39aa72d1a55f36293047f9769c0aa47a467ffb110eaeeeb888def9f9713",
  "notificationMetaData": {
    "environment": "NORMAL",
    "applicationId": "***",
    "packageName": "***",
    "type": 0,
    "purchaseToken": "***.*.***",
    "purchaseOrderId": "***.***"
  },
  "notificationVersion": "v3",
  "signedTime": 1702607152698
}
```

NotificationPayload example (non-renewable subscription)

```
{
  "notificationType": "DID_NEW_TRANSACTION",
  "notificationSubtype": "INITIAL_BUY",
  "notificationRequestId": "7f67e39aa72d1a55f36293047f9769c0aa47a467ffb110eaeeeb888def9f9713",
  "notificationMetaData": {
    "environment": "NORMAL",
    "applicationId": "***",
    "packageName": "***",
    "type": 3,
    "purchaseToken": "***.*.***",
    "purchaseOrderId": "***.***"
  },
  "notificationVersion": "v3",
  "signedTime": 1702607152698
}
```

NotificationPayload example (auto-renewable subscription)

```
{
  "notificationType": "DID_NEW_TRANSACTION",
  "notificationSubtype": "INITIAL_BUY",
  "notificationRequestId": "6d5882d55c8e5136f2348b8e13b4aaad6d0938898b7e5efdc13f7c7130286f8c",
  "notificationMetaData": {
    "environment": "NORMAL",
    "applicationId": "***",
    "packageName": "***",
    "type": 2,
    "currentProductId": "1701072721154732",
    "subGroupId": "1701072721154732",
    "subGroupGenerationId": "f7967e2439769fbb3c155a50d2cdd6a8cc8f7750cac7bf78b6f5d65c97c34deb",
    "subscriptionId": "1701072722814.ADE66B39.4732",
    "purchaseToken": "***.*.***",
    "purchaseOrderId": "***.*.***"
  },
  "notificationVersion": "v3",
  "signedTime": 1701072726860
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

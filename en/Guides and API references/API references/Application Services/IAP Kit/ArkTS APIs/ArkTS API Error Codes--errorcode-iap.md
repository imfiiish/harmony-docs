---
title: "ArkTS API Error Codes"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-iap
fileName: errorcode-iap
lang: en
section: "Guides and API references > API references > Application Services > IAP Kit > ArkTS APIs"
updated: "2026-12-02 11:55:00"
---
# ArkTS API Error Codes

This section describes only module-specific error codes. For details about universal error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

If the issue persists, [submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/). Huawei will get back to you as soon as possible.

#### 1001860000 Operation Canceled by User

**Message**

The operation was canceled by the user.

**Description**

The user canceled the current operation.

**Possible Causes**

The user canceled the current operation.

**Solution**

Display a message to the user that the operation is canceled.

#### 1001860001 Internal Error

The system reports different error information based on the actual error cause. The details are as follows:

#### IAP is not activated.

**Message**

System internal error. Failure reason: IAP is not activated.

**Description**

IAP Kit is not activated.

**Possible Causes**

IAP Kit is not enabled.

**Solution**

Ensure that IAP Kit is enabled and activated by referring to [Enabling and Activating IAP Kit](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/iap-enable-in-app-purchases).

#### Device certifcate exception.

**Message**

System internal error. Failure reason: Device certifcate exception.

**Description**

The device certificate is abnormal.

**Possible Causes**

The device certificate is abnormal.

**Solution**

Use another device and try again.

#### 1001860002 App Not Authorized to Call the API

**Message**

The application is not authorized.

**Description**

The app is not authorized to call the API.

**Possible Causes**

1. The app signature or identity information is incorrectly configured.
2. The app does not have the IAP service enabled.

**Solution**

1. Check relevant items by referring to [Configuring App Identity Information](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/iap-config-app-identity-info) and [(Conditionally mandatory) Adding a Public Key Fingerprint](https://developer.huawei.com/consumer/en/doc/harmonyos-guides/application-dev-overview#conditionally-mandatory-adding-a-public-key-fingerprint).
2. Check whether the automatic signing mode is used by referring to [Configuring Signing Information](https://developer.huawei.com/consumer/en/doc/harmonyos-guides/application-dev-overview#configuring-signing-information). If so, use the manual signing mode.
3. To use the IAP service, you must enable and activate it. For details, please refer to [Enabling and Activating IAP Kit](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/iap-enable-in-app-purchases).

#### 1001860003 Invalid Product Information

The system reports different error information based on the actual error cause. The details are as follows:

#### Product status is not online.

**Message**

Invalid product information. Failure reason: Product status is not online.

**Description**

The product is offline.

**Possible Causes**

The status of the created product is abnormal (draft, to be submitted, or rejected).

**Solution**

Sign in to [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html). Click **Apps and atomic services**, select the app to which the product belongs from the app list, and go to **Operate** > **Product Management** > **Products**. Then, check whether the product exists and is correct and whether the product information has been submitted for review and approved. If the product is not approved, you can use a sandbox account to test the product. For details, please refer to [Sandbox Testing](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/iap-sandbox).

#### The product type or product id does not match.

**Message**

Invalid product information. Failure reason: The product type or product id does not match.

**Description**

The product type or ID does not match.

**Possible Causes**

The transferred product ID or type is incorrect, or the product price is not configured.

**Solution**

Sign in to [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html). Click **Apps and atomic services**, select the app to which the product belongs from the app list, and go to **Operate** > **Product Management** > **Products**. Then, check whether the product ID and type are correct and whether the product price has been configured.

#### The In-App Purchases Service is not activated.

**Message**

The application is not authorized. Failure reason: The In-App Purchases Service is not activated.

**Description**

IAP Kit is not activated.

**Possible Causes**

IAP Kit is not enabled.

**Solution**

Ensure that IAP Kit is enabled and activated by referring to [Enabling and Activating IAP Kit](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/iap-enable-in-app-purchases).

#### 1001860004 API Calls Too Frequent

**Message**

Too frequent API calls.

**Description**

API calls are too frequent.

**Possible Causes**

The API call interval is too short.

**Solution**

Control the API call frequency. The current default interval for accessing this API is 5 seconds. In the future, IAP Kit may adjust the call frequency limit up or down as needed.

#### 1001860005 Network Connection Error

**Message**

Network connection error.

**Description**

The network is abnormal.

**Possible Causes**

Check the network.

**Solution**

Display a message to users, asking them to check the network.

#### 1001860007 App Not Released in the Specified Location

**Message**

The app to which the product belongs is not released in a specified location.

**Description**

The app to which the product belongs is not released to specified countries or regions.

**Possible Causes**

The app to which the product belongs is not released to specified countries or regions.

**Solution**

Sign in to [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html). Click **My apps**, select an app, and go to **Distribute** > **Version information** > **Draft**. Then, check the countries or regions to which the app will be released.

#### 1001860050 HUAWEI ID Not Signed In

**Message**

The HUAWEI ID is not signed in.

**Description**

No HUAWEI ID is signed in.

**Possible Causes**

No HUAWEI ID is signed in.

**Solution**

Guide the user to sign in with a HUAWEI ID.

#### 1001860051 Purchase Failure Because the User Already Owns the Product

**Message**

Failed to purchase a product because the user already owns the product.

**Description**

The purchase failed because the user already owns the product.

**Possible Causes**

The product has already been purchased.

**Solution**

You can use the [queryPurchases](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-iap#iapquerypurchases) API to check whether the user has purchased the product.

- If the product is a consumable or non-renewable subscription, check whether it has been delivered. If the product has been delivered, call the [finishPurchase](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-iap#iapfinishpurchase) API to complete the purchase so that the product can be purchased again in the future.
- If the product is a non-consumable or auto-renewable subscription, it can only be purchased once.

#### 1001860052 Delivery Failed Because the Product Was Not Paid For

**Message**

The purchase cannot be finished because the user has not paid for it.

**Description**

Failed to deliver the product because the user has not paid for it.

**Possible Causes**

1. The user has not purchased the product.
2. Parameter transfer error.

**Solution**

1. You can use the [queryPurchases](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-iap#iapquerypurchases) API to check whether the user has purchased the product.
2. Check whether the input parameters of the API that reports the error are correct.

#### 1001860053 Repeated Delivery

**Message**

The purchase has been finished and cannot be finished again.

**Description**

The product has been delivered. No more delivery is needed.

**Possible Causes**

The product has been delivered. No more delivery is needed.

**Solution**

You can call the [queryPurchases](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-iap#iapquerypurchases) API to check whether there is a delivery acknowledge record of the product.

#### 1001860054 Service Area Unsupported by IAP Kit

**Message**

The country or region of the signed-in HUAWEI ID does not support IAP.

**Description**

The country or region to which the signed-in HUAWEI ID belongs is not supported by IAP Kit.

**Possible Causes**

The country or region to which the signed-in HUAWEI ID belongs is not supported by IAP Kit.

**Solution**

For signed-in HUAWEI IDs whose service area is not within the Chinese mainland, you are advised to hide IAP Kit-related functions within your app.

#### 1001860056 Transaction Rejected

**Message**

The user is not allowed to make purchase.

**Description**

The user transaction is rejected.

**Possible Causes**

The transaction behavior triggers IAP Kit's risk control.

**Solution**

Try again later or change the payment method.

#### 1001860057 App Not Signed with a Debug Certificate

**Message**

The app provision type is not debug.

**Description**

The app is not signed with a debug certificate.

**Possible Causes**

The app is not signed with a debug certificate.

**Solution**

Build the app signed with a debug certificate by following these steps:

1. Manual signing: You need to [apply for a debug certificate](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-debug-cert-0000002283256797) in AppGallery Connect, [register a debug device](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-add-device-0000002283189937), [apply for a debug profile](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-debug-profile-0000002248181278), and then [manually configure the signing information](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-signing-manual).
2. [Configure the public key fingerprint](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-cert-fingerprint-0000002278002933) in [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html).

#### 1001860058 HUAWEI ID Not a Test Account

**Message**

The HUAWEI ID is not test account.

**Description**

The signed-in HUAWEI ID is not a test account.

**Possible Causes**

The HUAWEI ID is not configured as a test account under **Users and permissions** in [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html).

**Solution**

Configure a test account under **Users and permissions** in [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html). For details, please refer to [Preparing for Sandbox Testing](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/iap-sandbox#preparing-for-sandbox-testing).

#### 1001860059 Invalid Promotional Offer ID

**Message**

Invalid promotional offer id.

**Description**

Invalid promotional offer ID.

**Possible Causes**

Promotional offers for custom user groups are not configured for the product during the task of [configuring product information](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/iap-config-product).

**Solution**

You can use the [queryProducts](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-iap#iapqueryproducts-1) API to check whether there are promotional offers set for the product. For details, please refer to [Setting Promotional Prices](https://developer.huawei.com/consumer/en/doc/app/set-0000001931995712).

#### 1001860060 Invalid Signature Information

**Message**

Invalid purchase signature.

**Description**

Invalid signature information.

**Possible Causes**

The signing key or signing parameters are invalid, or the signing process failed.

**Solution**

You can refer to [Generating a Signed Purchase Parameter for a Promotion](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-server-subscribe-offer-sign) for the signing process.

#### 1001860061 Product Already or Being Refunded

**Message**

The purchase has been refunded or in refund.

**Description**

The product has been refunded or is being refunded.

**Possible Causes**

The product has been refunded or is in the process of being refunded.

**Solution**

Configure your app to guide users to the order details page to view the refund status.

#### 1001860062 Refunds Not Allowed

**Message**

Refund is not allowed.

**Description**

The order cannot be refunded.

**Possible Causes**

Refunds are not available for this order. Currently, the refund API integrated in the app is applicable only to non-game scenarios.

**Solution**

Make sure that the refund entry is unavailable in game scenarios.

#### 1001860064 Purchase Order Cannot Be Found for the Signed-In HUAWEI ID

**Message**

The purchase order is not found for the signed-in HUAWEI ID.

**Description**

The purchase order cannot be found under the currently signed-in HUAWEI ID.

**Possible Causes**

The HUAWEI ID currently signed in does not match the account associated with the order, or the order does not exist.

**Solution**

Check whether the HUAWEI ID signed in on the device matches the app account associated with the order, and verify that the provided order number is correct.

#### 1001860065 Operation Not Supported

**Message**

The operation is not supported.

**Description**

The operation is not supported.

**Possible Causes**

1. The app is not available in the country or region where the user's account is registered.
2. The order was completed less than 48 hours ago or more than 36 months ago.
3. The order is abnormal.
4. An offline invoice has already been issued for the order.
5. The order has been fully refunded.
6. The actual amount paid for the order is 0.
7. The order was paid entirely using HUAWEI Points.
8. The device does not support the operation.

**Solution**

Check whether the order has any of the issues listed above.

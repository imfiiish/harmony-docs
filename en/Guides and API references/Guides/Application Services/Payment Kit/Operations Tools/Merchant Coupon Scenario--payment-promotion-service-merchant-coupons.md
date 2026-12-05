---
title: "Merchant Coupon Scenario"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/payment-promotion-service-merchant-coupons
fileName: payment-promotion-service-merchant-coupons
lang: en
section: "Guides and API references > Guides > Application Services > Payment Kit > Operations Tools"
updated: "2026-12-02 11:48:34"
---
# Merchant Coupon Scenario

#### Use Cases

Huawei Pay provides an electronic coupon solution for merchants, allowing merchants to create, release, claim, redeem, and query coupons. Merchants can customize the rules and usage of their coupons. They can also synchronize coupons from their own marketing systems to Huawei traffic scenarios (such as daily rewards, search, brand zone, and payment success screen) and their own traffic for coupon distribution and operations.

Merchants or service providers who are willing to develop their own coupons can use APIs to perform full-link operations such as creating, releasing, claiming, redeeming, and querying merchant coupons.

Supported merchant models: direct merchant, platform merchant, and service provider

The following figure shows the merchant coupon style (customized by the merchant) visible to users in HUAWEI Wallet.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/54/v3/NxW56C60Qz2F0UJcjhKcMA/en-us_image_0000002828550463.png?HW-CC-KV=V1&HW-CC-Date=20261205T130503Z&HW-CC-Expire=31536000000&HW-CC-Sign=55D3675CD8AFAF73F54181188661898CE88B62756D8E3238BF8CCBD466EDF3BA)

#### Integration Prerequisites

1. The merchant has a marketing system, development capabilities, and an app or atomic service.
2. The merchant has completed [registration](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/payment-merc-regist-apply) in Huawei Pay.

#### Business Models

#### Supported Coupon Types

Three types of merchant coupons are supported: rewards coupon, discount coupon, and exchange coupon.

| Type | Description |
| --- | --- |
| Rewards coupon | A coupon that offers a reduction of CNYX for an order over CNYX (for example, a coupon that offers a reduction of CNY5 for an order over CNY10). The merchant can specify the applicable products in the coupon usage description (for example, applicable to all products, applicable to all products except special offers, or applicable to products of the XX brand). |
| Discount coupon | A coupon that offers a discount of X for an order over CNYX (for example, a coupon that offers a 50% discount for an order over CNY10). The merchant can specify the applicable products in the coupon usage description (for example, applicable to all products, applicable to all products except special offers, or applicable to products of the XX brand), thus creating discount coupons applicable to all products or discount coupons applicable to specific products. |
| Exchange coupon | A coupon that allows a user to exchange a product for an order over CNYX (for example, offering a taxi-ride coupon worth CNY10 at a special price of CNY5). Merchants can use exchange coupons to create free exchange coupons or special-price coupons. The merchant can specify the applicable products in the coupon usage description (for example, applicable to products of the XX brand or not applicable to XX products). |

#### Supported Coupon Code Types

Merchant coupon codes can be random or customized by merchants. Custom codes can be imported or specified during coupon distribution.

| **Mode** | Description |
| --- | --- |
| Random code | Merchants do not need to upload coupon codes in advance. When the merchant coupon distribution API is called, Huawei Pay generates a random coupon code and allocates it to the merchant coupon. |
| Imported code | The merchant uploads coupon codes to Huawei Pay in advance. When distributing a coupon to a user, Huawei Pay randomly selects a code from the imported codes (the code cannot be specified) and allocates it to the user. This mode is more applicable to merchant coupons distributed in Huawei Pay traffic scenarios (for example, the featured benefits screen of Huawei Pay). |
| Specified code | Merchants do not need to upload coupon codes in advance. When calling the merchant coupon distribution API, they need to enter the code information to be allocated to the user. This mode is more applicable to merchant coupons distributed in merchants' own traffic scenarios (for example, apps or atomic services). |

#### Supported Distribution Channels

Currently, merchant coupons can be distributed in merchants' own traffic scenarios and platform traffic scenarios.

| **Scenario** | Description |
| --- | --- |
| Merchants' own traffic | Merchant coupons can be distributed in apps or atomic services. |
| Platform traffic | Merchant coupons can be distributed in occasions such as daily rewards, search, brand zone, and payment success screen. |

#### Supported Redemption Methods

A merchant coupon can be redeemed in the online app/atomic service of the merchant. After claiming a merchant coupon, a user can touch the coupon in the card package to go to the merchant app/atomic service and use the coupon there. The merchant queries all merchant coupons claimed by the user and determines whether the user can use the merchant coupon based on the discount rules of the merchant. After the user uses the merchant coupon and completes the payment, the merchant calls the redemption API to mark the merchant coupon in the user's card package as redeemed.

#### Coupon Insertion into the Card Package and About-to-Expire Notification

After a user claims a merchant coupon, the coupon is automatically inserted into the user's card package. When a coupon is about to expire, the user will receive a notification indicating that the merchant coupon is about to expire.

#### Integration Process

| Step | Description |
| --- | --- |
| [Register a merchant](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/payment-merc-regist-apply) | Before starting development, you need to register with the Huawei Pay merchant platform. After successful registration, you need to [bind the merchant ID to an app ID](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/payment-binding-appid-to-merc). |
| [Prepare certificates](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/payment-certificates-config) | After signing in to the merchant platform, the merchant needs to upload the merchant certificate in certificate management. The merchant can perform transactions only after the merchant certificate is uploaded. The certificate must match the merchant ID and be valid. |
| Integrate merchant coupons | Complete the merchant coupon integration according to the [development procedure](#development-procedure). |

#### Service Process

#### Huawei Random Code Distribution

If the system has no special requirements for merchant coupon codes, the random code mode (HWPAY_MODE) is used. When distributing a merchant coupon on behalf of the merchant, Huawei randomly generates a coupon code and sends it to the user. After the coupon is successfully distributed, the coupon code used for the distribution is returned through a callback notification.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a6/v3/H0YidLUgTXCLBjttkJ31_A/en-us_image_0000002828670395.png?HW-CC-KV=V1&HW-CC-Date=20261205T130503Z&HW-CC-Expire=31536000000&HW-CC-Sign=948069003F1B7ACF06205A4209E94BA6E223A2D19048EC1121A60C73A0E69220)

**Coupon Batch Management**

1. The merchant server calls the [API for creating a merchant coupon batch](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-api-common-promotion-service-merc-coup-coupbatch-create) of the Payment Kit server to create a batch.
2. After the batch is created, the Payment Kit server returns the batch number.
3. If the merchant server does not record the batch information, it needs to call the [API for querying merchant coupon batch details](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-api-common-promotion-service-merc-coup-coupbatch-query) to obtain the batch inventory information, which is used to construct the request body of the API for modifying the batch budget.
4. The Payment Kit server returns the batch details to the merchant.
5. The merchant server calls the [API for modifying the merchant coupon batch budget](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-api-common-promotion-service-merc-coup-coupbatch-upbudge) of the Payment Kit server to modify the batch budget.
6. The Payment Kit server returns the batch budget modification result.

**Coupon Management**

If the merchant does not have a coupon system to record the user coupon list, the interaction process is as follows:

1. A user claims a coupon in the Huawei traffic scenario.
2. The Huawei traffic scenario calls the Payment Kit server API to send a coupon to the user.
3. The Payment Kit server sends a [coupon distribution event callback notification](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-api-common-promotion-service-merc-coup-ucoup-callback-distribute) to the merchant server through the callback URL set in the batch.
4. The user taps the button for using the coupon in the Huawei traffic scenario.
5. After the user taps the button, the user is redirected to the merchant server to use the coupon.
6. The merchant server calls the [API for querying the coupon list of a user](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-api-common-promotion-service-merc-coup-ucoup-query) of the Payment Kit server to query the coupon list of the user.
7. The Payment Kit server returns the coupon list.
8. After the user selects a coupon and places an order on the merchant server, the merchant server calls the [coupon redemption API](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-api-common-promotion-service-merc-coup-ucoup-use) to redeem the coupon and synchronizes the coupon status to the Payment Kit server.
9. After the coupon is successfully redeemed, the Payment Kit server returns the redemption result to the merchant server.
10. The user cancels the order on the merchant server.
11. During order cancellation, the merchant server calls the [API for requesting coupon return](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-api-common-promotion-service-merc-coup-ucoup-refund) of Huawei Pay to return the coupon.
12. After the coupon is successfully returned, the Payment Kit server returns the coupon return result to the merchant server.

If the merchant server records the user coupon list, the interaction process is as follows:

1. A user claims a coupon in the Huawei traffic scenario.
2. The Huawei traffic scenario calls the Payment Kit server API to send a coupon to the user.
3. The Payment Kit server sends a [coupon distribution event callback notification](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-api-common-promotion-service-merc-coup-ucoup-callback-distribute) to the merchant server through the callback URL set in the batch.
4. The merchant server maps the sent coupon code to the coupon code in its own system.
5. The user taps the button for using the coupon in the Huawei traffic scenario.
6. After the user taps the button, the user is redirected to the merchant server to use the coupon.
7. After the order is placed successfully, the merchant server calls the [coupon redemption API](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-api-common-promotion-service-merc-coup-ucoup-use) to redeem the coupon and synchronizes the coupon status to the Payment Kit server.
8. After the coupon status is successfully updated, the Payment Kit server returns the redemption result to the merchant server.
9. The user cancels the order on the merchant server.
10. During order cancellation, the merchant server calls the [API for requesting coupon return](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-api-common-promotion-service-merc-coup-ucoup-refund) of Huawei Pay to return the coupon.
11. After the coupon is successfully returned, the Payment Kit server returns the coupon return result to the merchant server.

#### Huawei Imported Code Distribution

If the Huawei merchant coupon system has special requirements for the coupon codes and merchants want to use their own coupon codes when their coupons are distributed in Huawei traffic scenarios, the merchants need to select the **MERCHANT_UPLOAD** mode when creating a coupon batch and synchronize their own coupon codes to the Huawei merchant coupon system through the [merchant coupon code upload API](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-api-common-promotion-service-merc-coup-coupbatch-upload). When distributing a merchant coupon on behalf of the merchant, the Huawei merchant coupon system randomly selects an uploaded coupon code for distributing a coupon to the user. After the coupon is successfully distributed, the coupon code used for the distribution is returned through a callback notification.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d8/v3/Imfp3UjaSPqxboFeaBZ9vw/en-us_image_0000002800270506.png?HW-CC-KV=V1&HW-CC-Date=20261205T130503Z&HW-CC-Expire=31536000000&HW-CC-Sign=4694F5495F9BDD00607D32C34CA632710055C443E30866FBAE7FE64168CA08A7)

**Coupon Batch Management**

1. The merchant server calls the [API for creating a merchant coupon batch](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-api-common-promotion-service-merc-coup-coupbatch-create) of the Payment Kit server to create a batch.
2. After the batch is created, the Payment Kit server returns the batch number.
3. The merchant server calls the [merchant coupon code upload API](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-api-common-promotion-service-merc-coup-coupbatch-upload) of the Payment Kit server to upload the codes.
4. The Payment Kit server returns the code upload result.
5. If the merchant server does not record the batch information, it needs to call the [API for querying merchant coupon batch details](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-api-common-promotion-service-merc-coup-coupbatch-query) to obtain the batch inventory information, which is used to construct the request body of the API for modifying the batch budget.
6. The Payment Kit server returns the batch details to the merchant.
7. The merchant server calls the [API for modifying the merchant coupon batch budget](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-api-common-promotion-service-merc-coup-coupbatch-upbudge) of the Payment Kit server to modify the batch budget.
8. The Payment Kit server returns the batch budget modification result.

**Coupon Management**

1. A user claims a coupon in the Huawei traffic scenario.
2. The Huawei traffic scenario calls the Payment Kit server API to send a coupon to the user.
3. The Payment Kit server sends a [coupon distribution event callback notification](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-api-common-promotion-service-merc-coup-ucoup-callback-distribute) to the merchant server through the callback URL set by the [merchant coupon batch creation API](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-api-common-promotion-service-merc-coup-coupbatch-create).
4. The user taps the button for using the coupon in the Huawei traffic scenario.
5. After the user taps the button, the user is redirected to the merchant server to use the coupon.
6. After the order is placed successfully, the merchant server calls the [coupon redemption API](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-api-common-promotion-service-merc-coup-ucoup-use) to redeem the coupon and synchronizes the coupon status to the Payment Kit server.
7. After the coupon status is successfully updated, the Payment Kit server returns the redemption result to the merchant server.
8. The user cancels the order on the merchant server.
9. During order cancellation, the merchant server calls the [API for requesting coupon return](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-api-common-promotion-service-merc-coup-ucoup-refund) of Huawei Pay to return the coupon.
10. After the coupon is successfully returned, the Payment Kit server returns the coupon return result to the merchant server.

#### Merchant-Specified Code Distribution

If the system has special requirements for merchant coupon codes and merchants only want to display the coupons claimed by users in their own apps in the Huawei traffic scenario, the merchant platform is used to distribute coupons with specified coupon codes (**MERCHANT_API** mode). When calling the API for distributing coupons, the coupon codes are synchronized to the Huawei merchant coupon system.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/31/v3/8wJaWX-sSbSmp7i_mBldFg/en-us_image_0000002800110570.png?HW-CC-KV=V1&HW-CC-Date=20261205T130503Z&HW-CC-Expire=31536000000&HW-CC-Sign=9F93E801EDCE74B74B6FAB1FBD855BCF6858BD9F61038A77ACD732887CAE5BA4)

**Coupon Batch Management**

1. The merchant server calls the [API for creating a merchant coupon batch](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-api-common-promotion-service-merc-coup-coupbatch-create) of the Payment Kit server to create a batch.
2. After the batch is created, the Payment Kit server returns the batch number.
3. If the merchant server does not record the batch information, it needs to call the [API for querying merchant coupon batch details](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-api-common-promotion-service-merc-coup-coupbatch-query) to obtain the batch inventory information, which is used to construct the request body of the API for modifying the batch budget.
4. The Payment Kit server returns the batch details to the merchant.
5. The merchant server calls the [API for modifying the merchant coupon batch budget](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-api-common-promotion-service-merc-coup-coupbatch-upbudge) of the Payment Kit server to modify the batch budget.
6. The Payment Kit server returns the batch budget modification result.

**Coupon Management**

1. The user claims a coupon on the merchant platform of the merchant server.
2. The merchant server calls the [coupon distribution API](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-api-common-promotion-service-merc-coup-ucoup-distribute) of the Payment Kit server to distribute a coupon to the user.
3. After the processing is complete, the Payment Kit server returns the coupon distribution result to the merchant platform.
4. The user taps the button for using the coupon in the Huawei traffic scenario.
5. After the user taps the button, the user is redirected to the merchant server to use the coupon.
6. After the order is placed successfully, the merchant server calls the [coupon redemption API](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-api-common-promotion-service-merc-coup-ucoup-use) to redeem the coupon and synchronizes the coupon status to the Payment Kit server.
7. After the coupon status is successfully updated, the Payment Kit server returns the redemption result to the merchant server.
8. The user cancels the order on the merchant server.
9. During order cancellation, the merchant server calls the [API for requesting coupon return](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-api-common-promotion-service-merc-coup-ucoup-refund) of Huawei Pay to return the coupon.
10. After the coupon is successfully returned, the Payment Kit server returns the coupon return result to the merchant server.

#### Development Procedure

- The following development procedure involves only server development. For details about the sample code of service API requests, please refer to [Service API Request](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/payment-server-connect#service-api-request).
- The callback URL of the [coupon distribution event callback notification](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-api-common-promotion-service-merc-coup-ucoup-callback-distribute) is the callback URL set through the **notifyConfig** field when the [API for creating a merchant coupon batch](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-api-common-promotion-service-merc-coup-coupbatch-create) is called. After receiving the callback notification, the merchant server can first perform [SM2-based signature verification](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-rest-overview#signature-verification-rules) on the returned payment information.

#### Huawei Random Code Distribution

**Coupon Batch Management (On-Server Development)**

Call the [API for creating a merchant coupon batch](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-api-common-promotion-service-merc-coup-coupbatch-create) to create a coupon batch. After the creation is successful, call the [API for modifying the merchant coupon batch budget](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-api-common-promotion-service-merc-coup-coupbatch-upbudge) to modify the batch budget.

**Coupon Management (On-Server Development)**

1. After the Payment Kit server API is called to distribute a coupon to a user (a random coupon code is generated and sent to the user) in the Huawei traffic scenario, a coupon distribution event callback is sent to the merchant server. For details about the callback, please refer to [coupon distribution event callback notification](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-api-common-promotion-service-merc-coup-ucoup-callback-distribute). (The merchant server maps the sent coupon code to the coupon code in its own system.)
2. The merchant server calls the [API for querying the coupon list of a user](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-api-common-promotion-service-merc-coup-ucoup-query) of the Payment Kit server to query the coupon list of the user. After the user selects a coupon and places an order on the merchant server, the merchant server calls the [coupon redemption API](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-api-common-promotion-service-merc-coup-ucoup-use) to redeem the coupon and synchronizes the coupon status to the Payment Kit server. If a user cancels an order on the merchant server, the merchant server calls the [API for requesting coupon return](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-api-common-promotion-service-merc-coup-ucoup-refund) of Huawei Pay to return the coupon and returns the coupon return result to the merchant server.

#### Huawei Imported Code Distribution

**Coupon Batch Management (On-Server Development)**

Call the [API for creating a merchant coupon batch](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-api-common-promotion-service-merc-coup-coupbatch-create) to create a coupon batch. After a coupon batch is created, call the [merchant coupon code upload API](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-api-common-promotion-service-merc-coup-coupbatch-upload) to upload coupon codes. After the coupon codes are uploaded, call the [API for modifying the merchant coupon batch budget](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-api-common-promotion-service-merc-coup-coupbatch-upbudge) to modify the batch budget.

**Coupon Management (On-Server Development)**

1. After a coupon is distributed to a user in the Huawei traffic scenario, a coupon distribution event callback is sent to the merchant server. For details about the callback, please refer to [coupon distribution event callback notification](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-api-common-promotion-service-merc-coup-ucoup-callback-distribute).
2. After the order is placed successfully, the merchant server calls the [coupon redemption API](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-api-common-promotion-service-merc-coup-ucoup-use) to redeem the coupon and synchronizes the coupon status to the Payment Kit server. If a user cancels an order on the merchant server, the merchant server calls the [API for requesting coupon return](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-api-common-promotion-service-merc-coup-ucoup-refund) of Huawei Pay to return the coupon and returns the coupon return result to the merchant server.

#### Merchant-Specified Code Distribution

**Coupon Batch Management (On-Server Development)**

Call the [API for creating a merchant coupon batch](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-api-common-promotion-service-merc-coup-coupbatch-create) to create a coupon batch. After the batch is created, call the [API for modifying the merchant coupon batch budget](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-api-common-promotion-service-merc-coup-coupbatch-upbudge) to modify the batch budget.

**Coupon Management (On-Server Development)**

1. The merchant server calls the [coupon distribution API](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-api-common-promotion-service-merc-coup-ucoup-distribute) to distribute a coupon to the user (in specified code mode. The coupon code is synchronized to the Huawei merchant coupon system when the API is called). After processing is complete, the Payment Kit server returns the coupon distribution result to the merchant platform.
2. After the order is placed successfully, the merchant server calls the [coupon redemption API](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-api-common-promotion-service-merc-coup-ucoup-use) to redeem the coupon and synchronizes the coupon status to the Payment Kit server. If a user cancels an order on the merchant server, the merchant server calls the [API for requesting coupon return](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-api-common-promotion-service-merc-coup-ucoup-refund) of Huawei Pay to return the coupon and returns the coupon return result to the merchant server.

#### Test and Rollout

1. Collect the mobile numbers corresponding to the Huawei IDs of the test personnel.
2. [Contact Huawei operations personnel](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/payment-service-support) to add the mobile numbers of the test personnel to the trustlist, perform the test, and provide the screen recording of the test result. The screen recording should include the complete process of merchant coupon claiming, display, and redemption.
3. Huawei operations personnel review the screen recording of the test. If no issue is found, they will configure the coupons to roll out on the entire network.

#### Extension

After implementing the preceding capabilities, you can also call the following APIs to perform other related operations.

[Modify basic information about a merchant coupon batch](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-api-common-promotion-service-merc-coup-coupbatch-update), [invalidate a coupon](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-api-common-promotion-service-merc-coup-ucoup-deactivate), [query details about a single coupon](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-api-common-promotion-service-merc-coup-ucoup-query-one), [set the callback notification URL](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-api-common-promotion-service-merc-coup-coupbatch-callbackurl-update), and [query the callback notification URL](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-api-common-promotion-service-merc-coup-coupbatch-callbackurl-select).

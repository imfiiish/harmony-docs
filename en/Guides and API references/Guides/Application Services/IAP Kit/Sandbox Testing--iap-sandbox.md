---
title: "Sandbox Testing"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/iap-sandbox
fileName: iap-sandbox
lang: en
section: "Guides and API references > Guides > Application Services > IAP Kit"
updated: "2026-12-02 11:48:23"
---
# Sandbox Testing

Sandbox testing allows you to simulate virtual payments for orders during the testing phase of IAP Kit integration.

You are advised to use sandbox testing to debug your virtual products while they are still in draft or pre-submission state, before you submit them for official review. By setting up sandbox test accounts, you can simulate real-world virtual product transactions. This allows you to identify and fix any issues during testing, ensuring a stable and smooth purchase experience for users once your products go live.

Sandbox orders are not real transactions and cannot be found in **Developer center** > **My reports** > **HUAWEI IAP**.

#### Preparing for Sandbox Testing

- Adding test accounts
  Before the test, you need to add test accounts in **Users and permissions** in [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html). These test accounts must be real HUAWEI IDs. Before performing tests in the IAP Kit sandbox environment on a device, sign in to the device with the test account already added. To add a test account, do as follows:
  1. Sign in to [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html) and click **Users and permissions**.
  2. Go to **Sandbox** > **Test accounts** and click **Add**.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/72/v3/zBba7wExSvugl9PDUn9DIg/en-us_image_0000002800270340.png?HW-CC-KV=V1&HW-CC-Date=20261205T130500Z&HW-CC-Expire=31536000000&HW-CC-Sign=A90A2605ED201FDCDC24C184066BC16FC739C476D9CF1EF690797D497195E7A4)
  3. Specify test account information and click **OK**.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/65/v3/nKM_RLh9SuqdJyOALG4Dmw/en-us_image_0000002800110408.png?HW-CC-KV=V1&HW-CC-Date=20261205T130500Z&HW-CC-Expire=31536000000&HW-CC-Sign=58CD35107E32E1EC2C994F7D818BC7729C2C0AE00F64D67D1F4CBB118EC12BC1)
  It takes 5 to 10 minutes for the configuration to take effect.
- Building an app with a debug signature
  Sandbox testing is available only for the app with a debug signature. To build a debug-signature app, perform the following steps:
  1. Manual signing: You need to [apply for a debug certificate](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-debug-cert-0000002283256797) in AppGallery Connect, [register a debug device](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-add-device-0000002283189937), [apply for a debug profile](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-debug-profile-0000002248181278), and then [sign your app manually](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-signing-manual).
  2. [Configure the public key fingerprint](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-cert-fingerprint-0000002278002933) in [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html).

#### Troubleshooting Sandbox Access Issues

If you fail to access the sandbox, please refer to [Preparing for Sandbox Testing](#preparing-for-sandbox-testing) to check the following items:

- Whether a test account has been added in [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html).
- Whether the app has a debug signature.

Besides, you can also use the [isSandboxActivated](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-iap#iapissandboxactivated) API within your app to figure out why the sandbox environment does not work.

#### Testing Consumable or Non-consumable Purchases

During sandbox testing, the [createPurchase](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-iap#iapcreatepurchase) API is called to bring up the checkout screen. Users go through the standard purchase process, but no actual charges will be incurred.

- The purchasing process in the sandbox environment mirrors that of the production environment, requiring users to bind a payment method. However, no actual charges will be incurred during this process.
- In the receipt information [PurchaseOrderPayload](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-data-model#purchaseorderpayload) of a successful payment, an **environment** field with the value **SANDBOX** will be included to indicate that this payment happens in the sandbox environment.
- In the sandbox environment, after a non-consumable is purchased, your app needs to acknowledge the delivery. Then, the non-consumable can be purchased again for testing purposes. After the delivery is acknowledged, the order cannot be queried through the [queryPurchases](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-iap#iapquerypurchases) API.
- A sandbox testing reminder will be displayed on the checkout screen and also the result screen, as shown in the figures below.

If the screens in the following figures are not displayed, it means this transaction is not in the sandbox environment, and further testing will incur real charges. Refer to [Troubleshooting Sandbox Access Issues](#troubleshooting-sandbox-access-issues) for a self-check.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8c/v3/fD-IWT_dTHa1rMQJzSngAg/en-us_image_0000002828550303.png?HW-CC-KV=V1&HW-CC-Date=20261205T130500Z&HW-CC-Expire=31536000000&HW-CC-Sign=A3B0D29A39F39D3457244EFB1E5004A6392815FB45D7C3A54C2217B1ED87ED11) ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/35/v3/SDM40t0JTGCYFd_3KvV8jA/en-us_image_0000002828670233.png?HW-CC-KV=V1&HW-CC-Date=20261205T130500Z&HW-CC-Expire=31536000000&HW-CC-Sign=0567027A688EE9E6AD8553C79C232244779694EE3FA0BDED918F37B421128EE8)

#### Testing Auto-renewable Subscriptions

The purchase process of auto-renewable subscriptions is similar to that of consumables and non-consumables. However, subscriptions introduce complexities like renewal result (successful or failed) and billing cycle. To help you test your app's subscription features faster, we have added a "time machine" in the sandbox environment. This makes subscription renewals happen much quicker. In the sandbox, 10 seconds is like a whole day in real life. For example, for a weekly subscription, the renewal will occur 70 seconds after the initial purchase is successful.

- The subscription process in the sandbox environment mirrors that of the production environment, requiring users to bind a payment method. However, no actual charges will be incurred during this process.
- In the receipt information [PurchaseOrderPayload](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-data-model#purchaseorderpayload) of a successful payment, an **environment** field with the value **SANDBOX** will be included to indicate that this payment happens in the sandbox environment.
- Auto-renewal processing does not require actual payment, and IAP Kit will return a success result directly.
- In the sandbox testing environment, once the user initiates the first subscription cycle, the system will automatically renew it five more times (six cycles in total). After that, the user must manually resume the subscription. If a [promotional offer](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/iap-subscription-functions#promotional-offers) is involved, the system will first complete auto-renewals for the promotional period, then proceed with the standard six-cycle renewal. In this case, the total number of renewals equals the number of promotional cycles plus six.
- A sandbox testing reminder will be displayed on the checkout screen and also the result screen, as shown in the figures below.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/df/v3/Qs2epXWGQNSNnUISgLL8yQ/en-us_image_0000002800270342.png?HW-CC-KV=V1&HW-CC-Date=20261205T130500Z&HW-CC-Expire=31536000000&HW-CC-Sign=F3223B637B2B91276EBE7CD9F8DC314805DFF373D30672AD54BB7B2437D1511F) ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cf/v3/28c9xkr8Qy-rWR4va0XY7w/en-us_image_0000002800110410.png?HW-CC-KV=V1&HW-CC-Date=20261205T130500Z&HW-CC-Expire=31536000000&HW-CC-Sign=00D74BBBE2DB61821F305C1B0972B395022AB0971F9B96FAF78A131A5B3CE7B6)

#### Testing Non-renewable Subscriptions

During sandbox testing, the [createPurchase](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-iap#iapcreatepurchase) API is called to bring up the checkout screen. Users go through the standard purchase process, but no actual charges will be incurred.

- The purchasing process in the sandbox environment mirrors that of the production environment, requiring users to bind a payment method. However, no actual charges will be incurred during this process.
- In the receipt information [PurchaseOrderPayload](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-data-model#purchaseorderpayload) of a successful payment, an **environment** field with the value **SANDBOX** will be included to indicate that this payment happens in the sandbox environment.
- A sandbox testing reminder will be displayed on the checkout screen and also the result screen, as shown in the figures below.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/68/v3/sRpllHIbRTy7ef3AtD5i2w/en-us_image_0000002828550305.png?HW-CC-KV=V1&HW-CC-Date=20261205T130500Z&HW-CC-Expire=31536000000&HW-CC-Sign=4451C07CF86C7CCD66754753E79A4A558D6AFACFD927D1B66444A64E0689B561) ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/23/v3/bMrCpftrRsaLL6IVU8mMzg/en-us_image_0000002828670235.png?HW-CC-KV=V1&HW-CC-Date=20261205T130500Z&HW-CC-Expire=31536000000&HW-CC-Sign=1E08B03B9ADF981B16E4F9BC7492A268BACAA3503EB42013066ADE014034AD68)

#### Testing Refund Requests

You can use a sandbox account to submit a refund request for an order generated in the sandbox environment. For this refund request, the IAP server will automatically skip the refund review and also the payment refunding to the original payment method (as no actual charges are made in the sandbox environment). The IAP server will automatically approve the refund request by default in the sandbox environment and simultaneously send a refund success event notification to your server. Upon receiving this notification, you can test scenarios such as in-app benefits revocation.

To test a refund request, proceed as follows:

1. Purchase a product with a sandbox account in the app's sandbox environment. A sandbox order is automatically created under **Settings** > **HUAWEI ID** > **Payment & purchases** > **Purchase history** on the test device.
2. Tap the sandbox order whose refund request is to be tested. Then, on the **Details** screen, tap **Report issue**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/32/v3/TZ_k7LQVTYOfx2jwqftX-w/en-us_image_0000002800270344.png?HW-CC-KV=V1&HW-CC-Date=20261205T130500Z&HW-CC-Expire=31536000000&HW-CC-Sign=3E9704805A31949522D72EC6E80F130862D8E3FC94D80ABB9E061F21A034181C)
3. On the **Report issue** screen, tap **Request refund**, select a reason, fill in necessary information, and tap **Submit**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9e/v3/mefqw4RZT0u2eKqxBP8r9A/en-us_image_0000002800110412.png?HW-CC-KV=V1&HW-CC-Date=20261205T130500Z&HW-CC-Expire=31536000000&HW-CC-Sign=DFBABAB1FBEE0F6CF6DE81F63913DABA0817461A852BA379E6ED67877B6127F8)![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ce/v3/Xn4oq2pQTu24MAqtEkY2OQ/en-us_image_0000002828550307.png?HW-CC-KV=V1&HW-CC-Date=20261205T130500Z&HW-CC-Expire=31536000000&HW-CC-Sign=1DEE599971ACEE3417CFBED28B51A27E82A03B2AFDD58C3F6154EBF8D4B734BB)
4. After the refund request is submitted, the IAP server skips both the refund review and the payment refunding to the original payment method. The IAP server then automatically approves the refund request and simultaneously sends a refund success event notification (**NotificationSubtype**: **REFUND_TRANSACTION**) to your server. If you have configured the address of the sandbox environment server, the notification will be sent to this server. For details, please refer to [Activating the In-App Purchases Service and Configuring Event Notifications](https://developer.huawei.com/consumer/en/doc/app/parameters-0000001931995692).
5. After receiving the refund success event notification, you can simulate in-app operations like revoking benefits for the involved sandbox account in the sandbox environment for testing purposes.

#### Clearing the Purchase History of a Sandbox Account

You can clear the purchase history of a sandbox account for a fresh start of more testing. Clearing the purchase history indicates that all purchase records (including auto-renewable subscriptions, consumables, and non-consumables) generated by the test account in the sandbox environment will be deleted. Then, the account can purchase auto-renewable subscriptions, consumables, and non-consumables in the sandbox environment again. The operation of clearing the purchase history cannot be undone. This operation does not affect data in the production environment.

Here are the steps to clear the purchase history of a sandbox account:

1. Sign in to [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html) and click **Users and permissions**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a5/v3/giqhuvLgTkWncfgRmSFsPQ/en-us_image_0000002828670237.png?HW-CC-KV=V1&HW-CC-Date=20261205T130500Z&HW-CC-Expire=31536000000&HW-CC-Sign=E40EACED7920730C40684C46C0DAEC5985A07272CBC8C14933E1A5E843B7BD0F)
2. In the navigation pane on the left, choose **Sandbox** > **Test accounts**, select a test account, and click **Clear purchase history** in the upper right corner.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/88/v3/Zf0tDNURROKZyL_R7Rp1Dg/en-us_image_0000002800270346.png?HW-CC-KV=V1&HW-CC-Date=20261205T130500Z&HW-CC-Expire=31536000000&HW-CC-Sign=A7DD8F31B31DF02F62510CE860AC009D248B5103A7C88A4365E45D34DB0D1984)
3. In the dialog box that is displayed, click **OK**. The purchase history of this account in the sandbox environment will be cleared, and this operation cannot be undone. If this account has a significant purchase history, the process of clearing its purchase history could be time-consuming.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b2/v3/8NGKJZbUT1quqkjyY8wk_w/en-us_image_0000002800110414.png?HW-CC-KV=V1&HW-CC-Date=20261205T130500Z&HW-CC-Expire=31536000000&HW-CC-Sign=3E957E015282771F47A4B6DEB9C36C69C0EE7DBF457C57745B6F15CDE1D40163)

#### Testing the Scenario Where a Product Purchase Fails

When the sandbox testing conditions are met, call the [createPurchase](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-iap#iapcreatepurchase) API to bring up the checkout screen. If the configuration for interrupting your test account's purchase flow is enabled, you will be blocked right after confirming an order. This is useful for you to test how your app's error handling for failed purchases. To simulate a purchase failure, follow these steps:

1. In [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html), [enable the configuration for interrupting your test account's purchase flow](https://developer.huawei.com/consumer/en/doc/doccenter-distribution/agc-help-testaccount-0000001146438651#section9546175114555).
  If you have changed the configuration for interrupting your test account's purchase flow, wait 3 to 5 minutes before placing an order to make sure that the configuration actually takes effect.
2. Try purchasing a consumable, non-consumable, non-renewable subscription, or auto-renewable subscription. The checkout screen is displayed as expected.
3. After confirming the purchase, you will see a message indicating that the service is unavailable and try again later, and your app will receive error [1001860056](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-iap#section1001860056-transaction-rejected) indicating that the transaction is rejected.
  If the purchase result is different from what is expected, wait 1 minute and try again.

#### Testing the Scenario Where a Subscription Auto-Renewal Fails

When the sandbox testing conditions are met and your test account has already purchased an auto-renewable subscription, you can simulate a failed renewal. To do this, first enable the configuration for interrupting your test account's purchase flow in AppGallery Connect. When the test account's subscription repeatedly fails to renew, the subscription will eventually expire. At this point, the IAP server will send a notification to your app server indicating the subscription has expired. Upon receiving this expiry event notification, you can test scenarios like revoking in-app benefits.

To simulate a subscription auto-renewal failure, follow these steps:

1. Try purchasing an auto-renewable subscription.
2. In [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html), [enable the configuration for interrupting your test account's purchase flow](https://developer.huawei.com/consumer/en/doc/doccenter-distribution/agc-help-testaccount-0000001146438651#section9546175114555).
  If you have changed the configuration for interrupting your test account's purchase flow, wait 3 to 5 minutes before placing an order to make sure that the configuration actually takes effect.
3. On the test device, go to **Settings** > **HUAWEI ID** > **Payment and purchases** > **Subscriptions** and check the details of the subscription mentioned in the preceding step. You will see a subscription auto-renewable exception message.

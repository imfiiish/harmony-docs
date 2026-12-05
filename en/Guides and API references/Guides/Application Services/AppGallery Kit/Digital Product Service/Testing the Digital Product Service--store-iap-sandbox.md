---
title: "Testing the Digital Product Service"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/store-iap-sandbox
fileName: store-iap-sandbox
lang: en
section: "Guides and API references > Guides > Application Services > AppGallery Kit > Digital Product Service"
updated: "2026-12-02 11:49:15"
---
# Testing the Digital Product Service

You can use the sandbox testing service to test processes like digital product purchase without real payment.

Sandbox orders are not real transactions and cannot be found in **Developer center** > **My reports** > **HUAWEI IAP**.

#### Preparing for Sandbox Testing

- Configuring a test account
  Before the test, you need to add test accounts in **Users and permissions** in [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html). These test accounts must be real HUAWEI IDs. Before performing tests in the IAP Kit sandbox environment on a HarmonyOS device, sign in to the device with the test account already configured. To add a test account, do as follows:
  1. Sign in to [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html) and click **Users and permissions**.
  2. Go to **Sandbox** > **Test accounts** and click **Add**.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ec/v3/nZRDwPBNRfK4bni8GiuA4w/en-us_image_0000002828550181.png?HW-CC-KV=V1&HW-CC-Date=20261205T130455Z&HW-CC-Expire=31536000000&HW-CC-Sign=F61BB59D6ACF90E8416538480CB0734E24792D11978817F0459D3A02E3998DAA)
  3. Specify test account information and click **OK**.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e9/v3/9cjjBJGARG-UkI1b-hvCxA/en-us_image_0000002828670111.png?HW-CC-KV=V1&HW-CC-Date=20261205T130455Z&HW-CC-Expire=31536000000&HW-CC-Sign=56AA61F216707447DBC2AFBBBE84BC62CCA83CEA7A4F07B93735D56683861ECF)
  A test account must be a registered HUAWEI ID. It takes 5 to 10 minutes for the configuration to take effect. Before starting sandbox testing, check whether the account you are using supports sandbox testing.
- Building an app with a debug signature
  Sandbox testing is available only for apps with a debug signature. To build an app with a debug signature, perform the following steps:
  1. Manual signing: [Request a debug certificate](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-debug-cert-0000002283256797), [register a debugging device](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-add-device-0000002283189937), and [request a debug profile](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-debug-profile-0000002248181278) in [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html), and then [manually sign the app](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-signing-manual).
  2. [Configure the public key fingerprint](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-cert-fingerprint-0000002278002933) in [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html).

#### Troubleshooting Sandbox Access Issues

If you fail to access the sandbox, please refer to [Preparing for Sandbox Testing](#preparing-for-sandbox-testing) to check the following items:

- Whether a test account has been added in [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html).
- Whether the app has a debug signature.

Besides, you can also use the [isSandboxActivated](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-iap#iapissandboxactivated) API within your app to figure out why the sandbox environment does not work.

#### Testing Consumable or Non-consumable Purchases

During sandbox testing, your app can bypass the actual payment process by calling the [createPurchase](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-iap#iapcreatepurchase) API to launch the payment screen and simulate a successful purchase.

- The purchase process in the sandbox environment mirrors that of the production environment, requiring users to bind a payment method. However, no actual charges will be incurred during this process.
- In the receipt information [PurchaseOrderPayload](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-data-model#purchaseorderpayload) of a successful purchase, the **environment** field with the value **SANDBOX** will be included to indicate that this purchase occurred in the sandbox environment.
- In the sandbox environment, after a non-consumable is purchased, your app needs to acknowledge the delivery to complete the purchase. Then, the non-consumable can be purchased again for testing purposes.
  In the production environment, a user can purchase the same non-consumable only once.
- A sandbox testing reminder will be displayed on the payment screen and a sandbox indicator will appear on the result screen, as shown in the figures below.

If you have not seen any sandbox testing reminder, it is because this purchase did not happen in the sandbox environment. If you continue with testing in this case, actual charges will be incurred. Check whether your app has met the two requirements listed in **Troubleshooting Sandbox Access Issues**. Besides, you can also use the [isSandboxActivated](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-iap#iapissandboxactivated) API within your app to figure out why the sandbox environment does not work.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/49/v3/XalxiGCNT9eXksyFTn33-Q/en-us_image_0000002800270220.png?HW-CC-KV=V1&HW-CC-Date=20261205T130455Z&HW-CC-Expire=31536000000&HW-CC-Sign=A021373C4A2680537FDB241EC25CBB6B75BAA5E619E65133F7D131521A234D44)

#### Testing Auto-renewable Subscriptions

The purchase process of auto-renewable subscriptions is similar to that of consumables and non-consumables. However, subscriptions introduce complexities like renewal result (successful or failed) and billing cycle. To help you test your app's subscription features faster, we have added a "time machine" in the sandbox environment. This makes subscription renewals happen more quickly. In the sandbox, 10 seconds is like a whole day in real life. For example, for a weekly subscription, the renewal will occur 70 seconds after the initial purchase is successful.

- The subscription process in the sandbox environment mirrors that of the production environment, requiring users to bind a payment method. However, no actual charges will be incurred during this process.
- In the receipt information [PurchaseOrderPayload](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-data-model#purchaseorderpayload) of a successful payment made through IAP Kit, the **environment** field with the value **SANDBOX** will be included to indicate that this purchase occurred in the sandbox environment.
- Auto-renewal processing does not require actual payment, and IAP Kit will return success directly.
- In the sandbox testing environment, once the user initiates the first subscription cycle, the system will automatically renew it five more times (six cycles in total). After that, the user must manually resume the subscription. If a [promotional offer](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/iap-subscription-functions#promotional-offers) is involved, the system will first complete auto-renewals for the promotional period, then proceed with the standard six-cycle renewal. In this case, the total number of renewals equals the number of promotional cycles plus six.
- A sandbox testing reminder will be displayed on the payment screen and a sandbox indicator will appear on the result screen, as shown in the figures below.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d/v3/y2OL76bITiCS7vpGJO_cdQ/en-us_image_0000002800110288.png?HW-CC-KV=V1&HW-CC-Date=20261205T130455Z&HW-CC-Expire=31536000000&HW-CC-Sign=96A387AA809E3BCF1103D41CCA3D7AF835F7F8440ED5235F2DC6772015F603CE)

#### Testing Non-renewing Subscriptions

During sandbox testing, the [createPurchase](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-iap#iapcreatepurchase) API is called to launch the payment screen. Users go through the standard purchase process, but no actual charges will be incurred.

- The purchase process in the sandbox environment mirrors that of the production environment, requiring users to bind a payment method. However, no actual charges will be incurred during this process.
- In the receipt information [PurchaseOrderPayload](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-data-model#purchaseorderpayload) of a successful payment made through IAP Kit, the **environment** field with the value **SANDBOX** will be included to indicate that this purchase occurred in the sandbox environment.
- A sandbox testing reminder will be displayed on the payment screen and a sandbox indicator will appear on the result screen, as shown in the figures below.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/44/v3/6Qovxep8RXSXDFTHwJjxLw/en-us_image_0000002828550183.png?HW-CC-KV=V1&HW-CC-Date=20261205T130455Z&HW-CC-Expire=31536000000&HW-CC-Sign=7BF5311C7D7B1503E5DECC3B2FE3B1E41B037374841D9ED5F333829447BB543C)

#### Clearing the Purchase History of a Sandbox Account

You can clear the purchase history of a sandbox account for a fresh start of more testing. Clearing the purchase history indicates that all purchase records (including auto-renewable subscriptions, consumables, and non-consumables) generated by the test account in the sandbox environment will be deleted. Then, the account can purchase auto-renewable subscriptions, consumables, and non-consumables in the sandbox environment again. The operation of clearing the purchase history cannot be undone. This operation does not affect data in the production environment.

Here are the steps to clear the purchase history of a sandbox account:

1. Sign in to [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html) and click **Users and permissions**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/47/v3/4R0XU8tSRbuKHy7b9rZ25A/en-us_image_0000002828670113.png?HW-CC-KV=V1&HW-CC-Date=20261205T130455Z&HW-CC-Expire=31536000000&HW-CC-Sign=D4310D6E23A25AE1F5C41F48DBDECF0EECBAFB1342A6EBD644752576FAB7492E)
2. In the navigation pane on the left, choose **Sandbox** > **Test accounts**, select a test account, and click **Clear purchase history** in the upper right corner.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c/v3/Qq22vDb2St2FUq21HtmrtA/en-us_image_0000002800270222.png?HW-CC-KV=V1&HW-CC-Date=20261205T130455Z&HW-CC-Expire=31536000000&HW-CC-Sign=4EFC01A4BF3994166417C23868C362E36962BBBACA96E5889A530CC0407E043A)
3. In the dialog box that is displayed, click **OK**. The purchase history of this account in the sandbox environment will be cleared, and this operation cannot be undone. If this account has a significant purchase history, the process of clearing its purchase history could be time-consuming.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d2/v3/jelfjNVvQOG2ybwWb9whhg/en-us_image_0000002800110290.png?HW-CC-KV=V1&HW-CC-Date=20261205T130455Z&HW-CC-Expire=31536000000&HW-CC-Sign=75F8EDD1C9B84C0EF5504A8419ADE3E3EC780312CDDFC528F24746BAB68C3352)

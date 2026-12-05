---
title: "Enabling Relevant Services and Setting Parameters"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/store-iap-config-agc
fileName: store-iap-config-agc
lang: en
section: "Guides and API references > Guides > Application Services > AppGallery Kit > Digital Product Service > Enabling the Digital Product Service"
updated: "2026-12-02 11:49:24"
---
# Enabling Relevant Services and Setting Parameters

Complete basic preparations and fingerprint configuration by referring to [Application Development Preparations](https://developer.huawei.com/consumer/en/doc/harmonyos-guides/application-dev-overview) before proceeding with subsequent development activities.

When [configuring the signing information](https://developer.huawei.com/consumer/en/doc/harmonyos-guides/application-dev-overview#configuring-signing-information), use the manual signing mode.

To integrate the digital product service, you need to [add a public key fingerprint](https://developer.huawei.com/consumer/en/doc/harmonyos-guides/application-dev-overview#conditionally-mandatory-adding-a-public-key-fingerprint).

#### Enabling the Merchant Service

To use Huawei's digital product service, you need to enable the Merchant Service. Sign in to [HUAWEI Developers](https://developer.huawei.com/consumer/en/) and go to **Console** > **Developer center** > **Merchant Service**.

You will receive your share of revenue from Huawei based on the bank account and currency that you have specified under **Merchant Service**. You need to provide the following information by referring to [Merchant Service](https://developer.huawei.com/consumer/en/doc/start/merchant-service-0000001053025967):

- Bank account information (bank country/region, bank name, branch name, account number, account name, and others)
- Tax information (address, tax qualification, tax registration number, and others)
- Contact information (operations, finance, legal, and business cooperation roles)

After your app has sold some digital products, you can sign to the HUAWEI Developers website, click **Console** in the upper right corner, and go to **My accounts** > **Credited**. Then, on the **Settlements** tab page, you can view your settlement sheets and submit them after confirmation. For more information, please refer to [Self-service Settlement Guide](https://developer.huawei.com/consumer/en/doc/start/checkoutguide-0000001053128363).

#### Enabling IAP Kit (HarmonyOS NEXT)

To use the digital product service, you must enable the API switch of IAP Kit (HarmonyOS NEXT). The service API switch applies to a single app. That is, you need to enable the switch for each app that needs to use the digital product service. For details, please refer to [Enabling the In-App Purchases (HarmonyOS NEXT) API](https://developer.huawei.com/consumer/en/doc/app/switch-0000001958955097).

#### Setting Service Parameters

After enabling the switch, it is necessary to activate **In-App Purchases (HarmonyOS NEXT)**. For details, please refer to [Activating the In-App Purchases Service and Configuring Event Notifications](https://developer.huawei.com/consumer/en/doc/app/parameters-0000001931995692).

- After a user makes a purchase, the server will send a notification to the specified address when a key event happens in the order or subscription process. For details, please refer to [Key Event Notifications](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-key-event-notifications).
- During debugging, you must [request a debug certificate](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-debug-cert-0000002283256797), [register a device](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-add-device-0000002283189937), and [request a debug profile again](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-debug-profile-0000002248181278) after enabling and activating IAP Kit. Then, you need to [manually sign your app](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-signing-manual).
- During release, you must [request a release certificate](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-release-cert-0000002283336729) and [request a release profile again](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-release-profile-0000002248341090) after enabling and activating IAP Kit. Then, you need to [manually sign your app](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-signing-manual).

#### Managing the Server-Side Key

The digital product server requires JSON Web Token (JWT) authorization for each server-side API request. You can use the API key downloaded from [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html) to sign the token and generate a JWT to authorize the server-side API request.

For details, please refer to [Creating a Key](https://developer.huawei.com/consumer/en/doc/app/key-0000001959074877), [Downloading a Key](https://developer.huawei.com/consumer/en/doc/app/download-0000001958955101), and [Revoking a Key](https://developer.huawei.com/consumer/en/doc/app/cancel-0000001931995696) to manage the server-side key.

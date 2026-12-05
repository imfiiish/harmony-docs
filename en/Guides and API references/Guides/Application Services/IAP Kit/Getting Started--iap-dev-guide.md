---
title: "Getting Started"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/iap-dev-guide
fileName: iap-dev-guide
lang: en
section: "Guides and API references > Guides > Application Services > IAP Kit"
updated: "2026-12-02 11:48:18"
---
# Getting Started

#### Quick Tutorial

Before developing an app, you can experience the app development process on [Codelab](https://developer.huawei.com/consumer/en/codelabsPortal/carddetails/tutorials_IAPKit-ArkTS).

#### Development Procedure

Follow the steps below to develop your app.

| No. | Step | Description |
| --- | --- | --- |
| 1 | [Enabling Merchant Service](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/iap-enable-merchant-service) | Before starting your development, make [necessary preparations](https://developer.huawei.com/consumer/en/doc/harmonyos-guides/application-dev-overview). When **configuring the signing information**, use the manual signing method. To enable IAP Kit, you need to enable Merchant Service first. Under **Merchant Service**, you need to specify the bank account and currency for receiving your share of revenue from Huawei. |
| 2 | [Creating a Project and App](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/iap-create-project-and-application) | Before app development, you need to create a project and app on [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html). |
| 3 | [Enabling and Activating IAP Kit](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/iap-enable-in-app-purchases) | You need to enable and activate IAP Kit before using it. |
| 4 | [(Optional) Setting Necessary Parameters](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/iap-set-necessary-parameters) | - Configure the address for receiving order/subscription-related notifications. - Configure the key. |
| 5 | [Configuring Products](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/iap-config-product) | You need to configure products on [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html). When an app calls the purchase API, the product ID and type configured here must be passed. |
| 6 | [Configuring Signing Information](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/iap-config-sign) | Configure signing information in DevEco Studio to ensure successful project compilation and development. |
| 7 | [Configuring App Identity Information](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/iap-config-app-identity-info) | Configure the bundle name and client ID in the project. |
| 8 | [Implementing the Purchase Process](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/iap-integrate-purchase) | - [Implementing the purchase process for consumables and non-consumables](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/iap-integrate-purchase): Implement the purchase process for consumables and non-consumables, including the product list display, purchase, and benefit distribution. For details, see [Implementing the Purchase Process](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/iap-integrate-purchase). - [Implementing auto-renewable subscriptions](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/iap-subscription-functions): Learn about the concepts and functions related to subscriptions by referring to [Understanding Auto-renewable Subscriptions](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/iap-subscription-functions). For details, see [Implementing the Purchase Process](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/iap-integrate-subscription). - [Implementing the purchase process for non-renewable subscriptions](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/iap-integrate-nonrenewable): Implement the purchase function for nonrenewable subscriptions, including the product list display, purchase, and benefit distribution. For details, see [Implementing the Purchase Process](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/iap-integrate-nonrenewable). **Note:** During development, you can use the [Sandbox Testing](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/iap-sandbox) auxiliary feature. Sandbox testing allows you to complete payment testing without actual payments during the integration and debugging process of IAP Kit. |

#### Sample Code

Refer to the [sample code](https://gitcode.com/HarmonyOS_Samples/iapkit-sample-clientdemo-arkts) to check how to implement the purchase process for consumables, non-consumables, and auto-renewable subscriptions in your app.

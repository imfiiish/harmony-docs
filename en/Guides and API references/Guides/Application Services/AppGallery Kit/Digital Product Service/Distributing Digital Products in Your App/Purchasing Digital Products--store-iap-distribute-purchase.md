---
title: "Purchasing Digital Products"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/store-iap-distribute-purchase
fileName: store-iap-distribute-purchase
lang: en
section: "Guides and API references > Guides > Application Services > AppGallery Kit > Digital Product Service > Distributing Digital Products in Your App"
updated: "2026-12-02 11:49:28"
---
# Purchasing Digital Products

#### Use Cases

Users can buy either consumables or non-consumables by making a one-time payment.

Users gain access to value-added app functions or content for a set duration upon purchasing an auto-renewable subscription. At the end of a billing cycle, the subscription will automatically renew for the next cycle unless the user cancels it.

Before integrating the digital product purchase capability, you first need to [configure digital products](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/store-iap-product) in [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html), for example, setting product IDs and prices. When a user initiates a purchase, the app that supports the digital product service will call the [createPurchase](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-iap#iapcreatepurchase) API of IAP Kit to bring up the checkout screen, which shows product information such as the name and price, for the user to complete the purchase.

#### Service Process and Development Procedure

#### Consumables or Non-consumables

Please refer to [Implementing the Purchase Process](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/iap-integrate-purchase).

#### Auto-renewable Subscriptions

Please refer to [Implementing the Purchase Process](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/iap-integrate-subscription).

#### Non-renewing Subscriptions

Please refer to [Implementing the Purchase Process](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/iap-integrate-nonrenewable).

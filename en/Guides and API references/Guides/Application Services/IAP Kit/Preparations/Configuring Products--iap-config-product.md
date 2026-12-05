---
title: "Configuring Products"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/iap-config-product
fileName: iap-config-product
lang: en
section: "Guides and API references > Guides > Application Services > IAP Kit > Preparations"
updated: "2026-12-02 11:48:41"
---
# Configuring Products

Before implementing the product purchase capability, you need to configure product information (including the product ID, type, name, and prices in different countries/regions) in [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html). When your app calls the API for in-app purchases, only the product ID and type will be passed, and IAP Kit will automatically show the product information (such as the name and price) based on the country or region to which the user account belongs.

#### Configuring a Consumable, Non-consumable, or Non-renewable Subscription

- Add a consumable, non-consumable, or non-renewable subscription. For details, please refer to [Adding a Single Product > Non-subscriptions](https://developer.huawei.com/consumer/en/doc/app/non-subscription-0000001959074885).
- Set a promotional price (targeted at specific user groups) for a consumable, non-consumable, or non-renewable subscription. For details, please refer to [Setting Promotional Prices](https://developer.huawei.com/consumer/en/doc/app/promotion-non-subscription-0000001931836332#section1429175616582).
- [Modify the configurations (such as the product name and price)](https://developer.huawei.com/consumer/en/doc/app/revise-non-subscription-0000001931836328) of a consumable, non-consumable, or non-renewable subscription.

#### Configuring an Auto-renewable Subscription

- [Add a subscription group](https://developer.huawei.com/consumer/en/doc/app/gain-0000001959074909) first, and then specify the subscription group when [creating an auto-renewable subscription](https://developer.huawei.com/consumer/en/doc/app/non-subscription-0000001958955109).
- Set promotions for an auto-renewable subscription, including [introductory offers](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/iap-subscription-functions#promotional-offers) (for new users), [promotional offers](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/iap-subscription-functions#promotional-offers) (for specific user groups), and [win-back offers](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/iap-subscription-functions#promotional-offers) (for users considering cancellation and will be available soon). For details, please refer to [Setting Promotional Prices > Auto-renewable Subscriptions](https://developer.huawei.com/consumer/en/doc/app/promotion-renewal-0000001959074897#section128611895910).
- [Modify the configurations (such as the product name and price) of an auto-renewable subscription](https://developer.huawei.com/consumer/en/doc/app/revise-renewal-0000001959074893).

[AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html) does not automatically update your product prices based on the latest exchange rates. Regularly update the prices yourself by referring to [Modifying a Single Product](https://developer.huawei.com/consumer/en/doc/app/single-0000001931995708).

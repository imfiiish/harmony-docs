---
title: "Configuring Digital Products in AppGallery Connect"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/store-iap-product-agc
fileName: store-iap-product-agc
lang: en
section: "Guides and API references > Guides > Application Services > AppGallery Kit > Digital Product Service > Configuring Digital Products"
updated: "2026-12-02 11:49:28"
---
# Configuring Digital Products in AppGallery Connect

You can use the Huawei Product Management System to host digital product information on the Huawei server, facilitating management of product prices and global promotions of your app. Configure the products you want to sell within your app in AppGallery Connect, by specifying the product ID, type, name, prices in different countries/regions, and other necessary information. When your app calls the API for in-app purchases, only the product ID and type need to be passed, and the system will automatically show the product information (such as the name and price) based on the country/region to which the user account belongs.

- Add a consumable, non-consumable, or non-renewing subscription. For details, please refer to [Adding a Single Product > Non-subscriptions](https://developer.huawei.com/consumer/en/doc/app/non-subscription-0000001959074885).
- Add an [auto-renewable subscription](https://developer.huawei.com/consumer/en/doc/app/non-subscription-0000001958955109).
- [Set promotional prices](https://developer.huawei.com/consumer/en/doc/app/set-0000001931995712) for digital products.

[AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html) does not automatically update your product prices based on the latest exchange rates. Regularly [update the prices by yourself](https://developer.huawei.com/consumer/en/doc/app/single-0000001931995708). (How to update: Go to the price editing page, click the **Refresh** button, and save the settings.)

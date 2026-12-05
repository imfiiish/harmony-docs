---
title: "Integration Process"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/store-iap-preparations
fileName: store-iap-preparations
lang: en
section: "Guides and API references > Guides > Application Services > AppGallery Kit > Digital Product Service"
updated: "2026-12-02 11:48:39"
---
# Integration Process

1. **Enabling the digital product service**
  Complete basic preparations and fingerprint configuration by referring to [Application Development Preparations](https://developer.huawei.com/consumer/en/doc/harmonyos-guides/application-dev-overview) before proceeding with subsequent development activities. To call APIs of the digital product service, you need to [enable the digital product service](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/store-iap-config-agc), toggle on the API switch, and set service parameters.
2. **Configuring digital products**
  You need to enter product information (including the product ID, product type, product prices in different countries/regions, and product name) in advance. When your app calls the purchase API, only the configured product ID and product type need to be passed. Currently, you can configure the settings through [AppGallery Connect](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/store-iap-product-agc) and the [Server API](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/store-iap-product-server).
3. **Distributing digital products in your app**
  Currently, you can display and [distribute digital products](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/store-iap-distribute-query) in your app. After you have configured digital products and integrated the digital product purchase capability, when a user initiates a purchase in your app, relevant APIs will be called. This will display the order page to show information such as the product name and price. The user can then confirm and complete the transaction.
4. **Testing the digital product service**
  You can use the sandbox testing service to test processes like digital product purchase without real payment. Before the test, you need to add test accounts in **Users and permissions** in [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html#/). These test accounts must be real HUAWEI IDs. Before performing tests in the IAP sandbox environment on a device, sign in to the device with the test account already configured. For details, please refer to [Testing the Digital Product Service](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/store-iap-sandbox).

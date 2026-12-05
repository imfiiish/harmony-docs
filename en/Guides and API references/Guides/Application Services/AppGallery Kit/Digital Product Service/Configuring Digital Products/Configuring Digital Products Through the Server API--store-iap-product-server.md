---
title: "Configuring Digital Products Through the Server API"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/store-iap-product-server
fileName: store-iap-product-server
lang: en
section: "Guides and API references > Guides > Application Services > AppGallery Kit > Digital Product Service > Configuring Digital Products"
updated: "2026-12-02 11:49:33"
---
# Configuring Digital Products Through the Server API

You can also call APIs of the [Product Management System](https://developer.huawei.com/consumer/en/doc/AppGallery-connect-References/agcapi-pmsapi-0000001162548121) to create, query, update, and manage promotions for in-app digital products, and set prices locally for products distributed across the world.

The basic process is as follows:

- [Obtain server authorization using the API client or OAuth client mode](https://developer.huawei.com/consumer/en/doc/AppGallery-connect-Guides/agcapi-getstarted-0000001111845114).
- [Create a single product or create products in batches](https://developer.huawei.com/consumer/en/doc/AppGallery-connect-Guides/agcapi-pms-add_product-0000001115868326). You can also [manage digital products](https://developer.huawei.com/consumer/en/doc/app/digital-goods-manage-0000001959074881) in AppGallery Connect.
- [Query and update product information](https://developer.huawei.com/consumer/en/doc/AppGallery-connect-Guides/agcapi-pms-manage_product-0000001162468125) after a product is created.
- [Activate and deactivate products](https://developer.huawei.com/consumer/en/doc/AppGallery-connect-Guides/agcapi-pms-manage_productstatus-0000001162548101). An activated product will be listed for sale. A deactivated product will be removed from sale, and all its ongoing promotions will be terminated immediately. Subscriptions that have taken effect will remain valid. You are advised to maintain the subscription service until the subscription has expired.
- [Manage promotions for subscriptions and non-subscriptions](https://developer.huawei.com/consumer/en/doc/AppGallery-connect-Guides/agcapi-pms-manage_product_prom-0000001116028236), including creating, updating, and querying promotions, setting the promotion period and countries/regions, and defining a promotional price.

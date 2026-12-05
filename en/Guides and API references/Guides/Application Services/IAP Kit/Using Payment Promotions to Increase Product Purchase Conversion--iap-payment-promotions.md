---
title: "Using Payment Promotions to Increase Product Purchase Conversion"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/iap-payment-promotions
fileName: iap-payment-promotions
lang: en
section: "Guides and API references > Guides > Application Services > IAP Kit"
updated: "2026-12-02 11:48:22"
---
# Using Payment Promotions to Increase Product Purchase Conversion

#### Overview

In the traditional purchase process, users may find it difficult to see the actual discounts available before placing an order, which can affect their purchase decisions. Starting from API version 26.0.1, IAP Kit provides the capability to query payment promotions. By allowing users to preview the actual discounts they can receive before making a purchase, this capability can increase purchase intent and effectively improve order conversion rates.

#### Development Preparations

Complete the basic preparations by referring to [Before You Start](https://developer.huawei.com/consumer/en/doc/harmonyos-guides/application-dev-overview), and then proceed with the following open capability preparations.

#### Development Procedure

**Sample Code**

```
import { iap } from '@kit.IAPKit';
import { BusinessError } from '@kit.BasicServicesKit';
import { common } from '@kit.AbilityKit';
import Logger from '../common/Logger';
// ...
  queryPaymentPromotion() {
    const context: common.UIAbilityContext = this.getUIContext().getHostContext() as common.UIAbilityContext;
    // Use the product ID set by you when configuring product information in AppGallery Connect as the value of productId.
    const parameter: iap.QueryPaymentPromotionParam[] = [{
      productId: 'testProduct01',
      microMarkedPrice: 1,
      currency: 'CNY',
    }];
    iap.queryPaymentPromotions(context, parameter).then((data: Array<iap.PaymentPromotion>) => {
      // The request succeeded.
      Logger.info(TAG, `Succeeded in querying paymentPromotions. data length: ${data?.length}`);
      // ...
    }).catch((err: BusinessError) => {
      // The request failed.
      Logger.error(TAG, `Failed to query paymentPromotions. Code is ${err.code}, message is ${err.message}`);
      // ...
    });
  }
```

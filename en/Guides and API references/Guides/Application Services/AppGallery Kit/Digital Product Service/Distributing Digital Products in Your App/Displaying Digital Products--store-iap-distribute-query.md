---
title: "Displaying Digital Products"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/store-iap-distribute-query
fileName: store-iap-distribute-query
lang: en
section: "Guides and API references > Guides > Application Services > AppGallery Kit > Digital Product Service > Distributing Digital Products in Your App"
updated: "2026-12-02 11:49:24"
---
# Displaying Digital Products

The digital product service provides apps that support consumable, non-consumable, non-renewing subscription, and auto-renewable subscription purchases with the capability to display information about available products.

#### Prerequisites

The digital product service is supported in the service area to which the HUAWEI ID currently in use belongs.

#### Development Procedure

1. Check whether IAP Kit is supported in the service area to which the HUAWEI ID currently in use belongs.
  To use IAP Kit, your app needs to send a [queryEnvironmentStatus](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-iap#iapqueryenvironmentstatus) request to this kit to check whether the service area to which the HUAWEI ID currently in use belongs is supported by IAP Kit.
  Currently, IAP Kit is available only in the Chinese mainland.
  ```
  import { iap } from '@kit.IAPKit';
  import { common } from '@kit.AbilityKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  import { UIContext } from '@kit.ArkUI'
  import { hilog } from '@kit.PerformanceAnalysisKit';
  
  const TAG: string = 'IAP'
  
  @Entry
  @Component
  struct IapView {
      // ...
      queryEnvironmentStatus() {
          const context: common.UIAbilityContext = UIContext.prototype.getHostContext() as common.UIAbilityContext;
          iap.queryEnvironmentStatus(context).then(() => {
              // The request succeeded.
              hilog.info(0, TAG, 'Succeeded in querying environment status.');
          }).catch((err: BusinessError) => {
              // The request failed.
              hilog.error(0, TAG, `Failed to query environment status. Code is ${err.code}, message is ${err.message}`);
              // ...
  
          });
      }
  
      // ...
  }
  ```
2. Query product information.
  Call the [queryProducts](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-iap#iapqueryproducts) API to obtain the product information configured in [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html). You need to include the product ID in [QueryProductsParameter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-iap#queryproductsparameter), and set **productType** according to your actual configuration. For a subscription, set **productType** to [iap.ProductType.AUTORENEWABLE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-iap#producttype).
  Upon a successful API call, IAP Kit will return the list of product information [Product](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-iap#product), including the product price, name, and description. Based on the returned [Product](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-iap#product) information, the app shows the list of products available for purchase.
  The [queryProducts](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-iap#iapqueryproducts) API can only query one type of product at a time, and each query should not exceed 200 records.
  ```
  import { iap } from '@kit.IAPKit';
  import { common } from '@kit.AbilityKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  import { UIContext } from '@kit.ArkUI'
  import { hilog } from '@kit.PerformanceAnalysisKit';
  
  const TAG: string = 'IAP'
  
  @Entry
  @Component
  struct IapView {
      // ...
  
      queryProducts() {
          const queryProductParam: iap.QueryProductsParameter = {
              // iap.ProductType.CONSUMABLE: consumable
              // iap.ProductType.NONCONSUMABLE: non-consumable
              // productType: iap.ProductType.AUTORENEWABLE: subscription
              productType: iap.ProductType.CONSUMABLE,
              // The queried products must have been configured in AppGallery Connect.
              productIds: ['ohos_consume_001']
          };
          const context: common.UIAbilityContext = UIContext.prototype.getHostContext() as common.UIAbilityContext;
          iap.queryProducts(context, queryProductParam).then((products: Array<iap.Product>) => {
              // The request succeeded.
              hilog.info(0, TAG, 'Succeeded in querying products.');
              // Show the product information.
              hilog.info(0, TAG, `products: ${JSON.stringify(products)}`);
          }).catch((err: BusinessError) => {
              // The request failed.
              hilog.error(0, TAG, `Failed to query products. Code is ${err.code}, message is ${err.message}`);
              // ...
          });
      }
  
      // ...
  }
  ```

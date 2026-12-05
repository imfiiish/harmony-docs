---
title: "Implementing the Purchase Process"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/iap-integrate-subscription
fileName: iap-integrate-subscription
lang: en
section: "Guides and API references > Guides > Application Services > IAP Kit > Product Purchase > Auto-renewable Subscription Purchase"
updated: "2026-12-02 11:49:31"
---
# Implementing the Purchase Process

#### Constraints

The capability of purchasing auto-renewable subscriptions is supported on phones, tablets, and PCs/2-in-1 devices. It is also supported on TVs starting from 5.1.1(19) and on car starting from 26.0.0.

#### Service Process

The following service process also applies to standalone apps. In a standalone app, the communication between the app server and the app happens on the app side. The interaction between the app server and the IAP server might not be handled.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fe/v3/RjvLoypHRSutu1Cvu4AwMw/en-us_image_0000002828550299.png?HW-CC-KV=V1&HW-CC-Date=20261205T130500Z&HW-CC-Expire=31536000000&HW-CC-Sign=239D725288660860BDFF9DB1D9AA4946082B483B0E2E77B5C3A8AA29255D550D)

**Displaying product information:**

1. The app sends a [queryEnvironmentStatus](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-iap#iapqueryenvironmentstatus) request to IAP Kit to check whether the service area to which the currently signed-in HUAWEI ID belongs is supported by IAP Kit.
  If the API returns the error code [1001860054](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-iap#section1001860054-service-area-unsupported-by-iap-kit), the app needs to hide the IAP functions.
2. The app sends a [queryProducts](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-iap#iapqueryproducts) request to IAP Kit to obtain the product information configured in [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html).
3. The app displays the list of products that can be purchased based on the returned product information, including the product name and price.

**Checking the service delivery status:**

1. The app sends a [queryPurchases](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-iap#iapquerypurchases) request to IAP Kit to obtain the list of active subscriptions. IAP Kit returns the [PurchaseData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-data-model#purchasedata) list. [PurchaseData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-data-model#purchasedata) is a JWS string that contains the relevant subscription information.
2. The app displays the product subscription status. The purchase entry of products in auto-renewal status needs to be shielded. Additionally, the app handles the delivery of the services.
3. If the delivery of a product is not acknowledged, after the product is delivered, the app sends a [finishPurchase](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-iap#iapfinishpurchase) request to IAP Kit to instruct the IAP server to update the delivery status of the product and complete the purchase process. After the app successfully executes [finishPurchase](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-iap#iapfinishpurchase), the IAP server marks the purchased products as delivered.
  This step can also be performed on the app server. The app server can call the IAP server's API for [Acknowledging the Delivery for a Subscription](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-confirm-purchase-for-sub) to acknowledge the delivery and complete the purchase process.

For details, please refer to [Product Delivery for an Active Subscription](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/iap-delivering-subscriptions#product-delivery-for-an-active-subscription).

**Initiating and confirming a purchase:**

1. After a user initiates a purchase, the app sends a purchase request to IAP Kit through [createPurchase](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-iap#iapcreatepurchase) or through the [IAP cashier component](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-cashier-component) (only for TV apps). The request contains information such as the product ID and product type. IAP Kit creates an order and displays the checkout screen.
2. Confirm the purchase result. If the purchase is successful, you can receive the purchase result through the app or app server. The app server is recommended for receiving the purchase result.
  **Method 1: Receive the purchase result through the app.**
  1. IAP Kit returns PurchaseData containing subscription status information when the user successfully purchases a product.
  2. The app reports PurchaseData to the app server.
  3. The app server decodes PurchaseData.jwsSubscriptionStatus and performs signature verification by referring to JWS Decoding and Signature Verification. Upon a successful verification, the SubGroupStatusPayload JSON string will be returned.
  **Method 2 (Recommended): Receive the purchase result through the app server.**
  1. To improve security, you can enable the [key event notification function](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-key-event-notifications) so that the IAP server sends a key event notification when the user successfully purchases a product.
  2. The app server parses **purchaseToken** and **purchaseOrderId** from NotificationPayload.[NotificationMetaData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-key-event-notifications#notificationmetadata) and queries the latest subscription status information from the IAP server through the API for [Querying the Subscription Status](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-query-subscription-status) to further guarantee the information accuracy.
  3. The IAP server returns [jwsSubGroupStatus](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-query-subscription-status#response-body).
  4. The app server decodes [jwsSubGroupStatus](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-query-subscription-status#response-body) and performs signature verification by referring to [JWS Decoding and Signature Verification](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-verifying-signature#jws-decoding-and-signature-verification). Upon a successful verification, the [SubGroupStatusPayload](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-data-model#subgroupstatuspayload) JSON string will be returned.

If the purchase fails, ensure that the product can be delivered correctly. For details, please refer to [Subscription Delivery Guarantee](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/iap-delivering-subscriptions#subscription-delivery-guarantee).

**Delivering the product:**

1. The app server processes product delivery once the purchase is confirmed. Check [SubGroupStatusPayload](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-data-model#subgroupstatuspayload).lastSubscriptionStatus.lastPurchaseOrder for whether the products are delivered. If not, deliver them and record the corresponding order information ([PurchaseOrderPayload](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-data-model#purchaseorderpayload)) for subsequent delivery status check.
  It is recommended that user services be associated with subscription status for standalone apps. The user will be entitled to access relevant services as long as the subscription is active.
2. The app queries the order delivery status from the app server.
3. The app server returns the delivery status and order information ([PurchaseOrderPayload](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-data-model#purchaseorderpayload)).
4. After a successful delivery, the app sends a [finishPurchase](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-iap#iapfinishpurchase) request to IAP Kit, notifying the IAP server to update the delivery status and complete the purchase process. After the app successfully executes [finishPurchase](../reference/iap-iap.md#iapfinishpurchase, the IAP server marks the purchased product as delivered. Then the products can be renewed properly.
  This step can also be performed on the app server. The app server can call the IAP server's API for [Acknowledging the Delivery for a Subscription](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-confirm-purchase-for-sub) to acknowledge the delivery and complete the purchase process.
  If this step is not performed for auto-renewable subscriptions, the subscription renewal will fail, and subscriptions in the same subscription group will fail to be switched.

#### Development Procedure

#### Displaying Product Information

1. Check whether IAP Kit is available for your app.
  To use IAP Kit, the app needs to send a [queryEnvironmentStatus](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-iap#iapqueryenvironmentstatus) request to this kit to check whether the service area to which the currently signed-in HUAWEI ID belongs is supported by IAP Kit.
  Currently, IAP Kit is available only in the Chinese mainland.

```
import { iap } from '@kit.IAPKit';
import { BusinessError } from '@kit.BasicServicesKit';
import { common } from '@kit.AbilityKit';
import Logger from '../common/Logger';
// ...
    const queryEnvCode = await this.queryEnv();
    if (queryEnvCode !== 0) {
      let queryEnvFailedText = 'This app does not support iap';
      if (queryEnvCode === iap.IAPErrorCode.ACCOUNT_TERRITORY_NOT_SUPPORTED) {
        // If the API returns the error code 1001860054, indicating that the service area of the user account is not supported by IAP Kit, the app needs to hide the IAP functions.
        queryEnvFailedText = 'The country or region of the signed-in HUAWEI ID does not support IAP.';
      }
      this.showFailedPage(queryEnvFailedText);
      return;
    }
    // ...
  async queryEnv(): Promise<number> {
    return new Promise<number>((resolve) => {
      iap.queryEnvironmentStatus(this.context).then(() => {
        Logger.info(TAG, 'Succeeded in querying environment status.');
        resolve(0);
      }).catch((err: BusinessError) => {
        Logger.error(TAG, `Failed to query environment status. Code is ${err.code}, message is ${err.message}`);
        resolve(err.code);
      });
    });
  }
```

1. Display the product list.
  The app calls the [queryProducts](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-iap#iapqueryproducts) API to obtain the product information configured in [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html). For a query request, the product IDs must be contained in [QueryProductsParameter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-iap#queryproductsparameter) and **productType** must be set to [iap.ProductType.AUTORENEWABLE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-iap#producttype).
  Upon a successful API call, IAP Kit will return the list of product information ([Product](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-iap#product)), including the product price, name, and description. Based on the returned [Product](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-iap#product) information, the app shows the list of products available for purchase.
  Each request to [queryProducts](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-iap#iapqueryproducts) can query only one product type, with a limit of up to 200 products. Otherwise, an error will be reported.

```
import { iap } from '@kit.IAPKit';
import { BusinessError } from '@kit.BasicServicesKit';
import { common } from '@kit.AbilityKit';
import Logger from '../common/Logger';
// ...
  async queryProducts(): Promise<number> {
    const productIds: string[] = ['Sub001', 'KH003', 'FH301'];
    return new Promise<number>((resolve) => {
      iap.queryProducts(this.getUIContext().getHostContext() as common.UIAbilityContext, productIds).then((result) => {
        Logger.info(TAG, 'Succeeded in querying products.');
        // Display product details.
        this.productInfoArray = result;
        resolve(0);
      }).catch((err: BusinessError) => {
        // An error occurs during product query.
        Logger.error(TAG, `Failed to query products. Code is ${err.code}, message is ${err.message}`);
        this.showFailedPage();
        resolve(err.code);
      });
    });
  }
```

#### Displaying the Subscription Status and Delivering Services

1. The app obtains the list of active subscriptions.
2. The app displays the product subscription status. The purchase entry of products in auto-renewal status needs to be shielded.
3. The app processes the delivery of services for active subscriptions.

For details, please refer to [Product Delivery for an Active Subscription](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/iap-delivering-subscriptions#product-delivery-for-an-active-subscription).

#### Initiating a Purchase

After a user initiates a purchase, the app sends a [createPurchase](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-iap#iapcreatepurchase) request to IAP Kit, asking it to show the checkout screen. Alternatively, the app sends a purchase request through the [embedded IAP cashier component](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-cashier-component) (only for TVs). For a purchase request, the ID (that you configure for an auto-renewable subscription beforehand in [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html) and must be still valid) must be contained in [PurchaseParameter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-iap#purchaseparameter) and **productType** must be set to [iap.ProductType.AUTORENEWABLE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-iap#producttype).

During development, you need to control the API call frequency. For details, please refer to [1001860004 API Calls Too Frequent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-iap#section1001860004-api-calls-too-frequent).

```
import { iap } from '@kit.IAPKit';
import { BusinessError } from '@kit.BasicServicesKit';
import { common } from '@kit.AbilityKit';
import Logger from '../common/Logger';
// ...
  subscribe(id: string, type: iap.ProductType) {
    try {
      const parameter: iap.PurchaseParameter = {
        productId: id,
        productType: type,
        developerPayload: 'test developer payload string.',
      };
      iap.createPurchase(this.getUIContext().getHostContext() as common.UIAbilityContext, parameter,
        (err: BusinessError, data: iap.CreatePurchaseResult) => {
          if (err) {
            // The request failed.
            const msg: string = `Failed to create purchase. Code is ${err.code}, message is ${err.message}`;
            Logger.error(TAG, msg);
            // The purchase failed.
            // ...
            return;
          }
          // The request succeeded.
          const msg: string = 'Succeeded in creating purchase.';
          Logger.info(TAG, msg);
          // The purchase succeeded. Process the purchase result.
          this.dealPurchaseData(data.purchaseData);
        });
    } catch (err) {
      const e: BusinessError = err as BusinessError;
      const msg: string = `Failed to create purchase. Code is ${e.code}, message is ${e.message}`;
      Logger.error(TAG, msg);
    }
  }
```

#### Processing the Purchase Result

**[Result 1: The purchase is successful.]**

1. For security purposes, it is recommended that your app server enable [key event notifications](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-key-event-notifications) to receive the purchase success result, [decode and verify the signature](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-verifying-signature#jws-decoding-and-signature-verification), and complete the purchase.
2. Make sure that the delivery is successful before the complete-the-purchase step. In this step, you can request the IAP server's API for [acknowledging the delivery for a subscription](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-confirm-purchase-for-sub) to acknowledge the delivery and complete the purchase process.

The following describes how to receive the purchase result through the app and process the result.

1. Upon a successful purchase, the app receives a [CreatePurchaseResult](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-iap#createpurchaseresult) object, in which [purchaseData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-data-model#purchasedata) contains the purchase result.
2. Decode [purchaseData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-data-model#purchasedata).jwsSubscriptionStatus and perform signature verification by referring to [JWS Decoding and Signature Verification](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-verifying-signature#jws-decoding-and-signature-verification). Upon a successful verification, the JSON string [SubGroupStatusPayload](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-data-model#subgroupstatuspayload) will be returned. It is recommended that the app send [purchaseData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-data-model#purchasedata) to the app server so that this task can be executed on the app server.
3. After the signature verification is successful, check whether the value of [SubGroupStatusPayload](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-data-model#subgroupstatuspayload).lastSubscriptionStatus.status is **1** (active). If so, the user will be entitled to access relevant services.
  You are advised to check the product delivery status of the order. If the product is not delivered, deliver it. After the delivery is successful, record relevant information such as [SubGroupStatusPayload](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-data-model#subgroupstatuspayload).lastSubscriptionStatus.lastPurchaseOrder for subsequent check.
4. Complete the purchase.
  After a successful delivery, the app sends the [finishPurchase](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-iap#iapfinishpurchase) request to acknowledge the delivery, telling the IAP server to update the delivery status and complete the purchase process. **productType**, **purchaseToken**, and **purchaseOrderId** in [PurchaseOrderPayload](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-data-model#purchaseorderpayload) must be passed to [FinishPurchaseParameter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-iap#finishpurchaseparameter) in the [finishPurchase](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-iap#iapfinishpurchase) request. Obtain [PurchaseOrderPayload](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-data-model#purchaseorderpayload) from [SubGroupStatusPayload](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-data-model#subgroupstatuspayload).lastSubscriptionStatus.lastPurchaseOrder. After the request is successful, the IAP server marks the product as delivered.
  JWSUtil is a custom class. For details, see [Sample Code](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/iap-dev-guide#sample-code).

```
import { iap } from '@kit.IAPKit';
import { BusinessError } from '@kit.BasicServicesKit';
import { common } from '@kit.AbilityKit';
import Logger from '../common/Logger';
import { JWSUtil } from '../common/JWSUtil';
import {
  FinishStatus,
  PurchaseData,
  PurchaseOrderPayload,
  SubGroupStatusPayload,
  SubStatus,
} from '../common/IapDataModel';
// ...
  dealPurchaseData(purchaseData: string) {
    try {
      // You are advised to send purchaseData to your app server for signature verification.
      const jwsSubscriptionStatus = (JSON.parse(purchaseData) as PurchaseData).jwsSubscriptionStatus;
      if (!jwsSubscriptionStatus) {
        Logger.error(TAG, 'dealPurchaseData, jwsSubscriptionStatus invalid');
        return;
      }
      // Decode jwsSubscriptionStatus and verify the signature.
      const subscriptionStatus = JWSUtil.decodeJwsObj(jwsSubscriptionStatus);
      if (!subscriptionStatus) {
        Logger.error(TAG, 'dealPurchaseData, subscriptionStatus invalid');
        return;
      }
      // Customize the SubGroupStatusPayload class. Check SubGroupStatusPayload for the information included in this class.
      const subGroupStatusPayload = JSON.parse(subscriptionStatus) as SubGroupStatusPayload;
      const lastSubscriptionStatus = subGroupStatusPayload.lastSubscriptionStatus;
      if (!lastSubscriptionStatus) {
        Logger.error(TAG, 'dealPurchaseData, lastSubscriptionStatus is invalid');
        return;
      }
      if (lastSubscriptionStatus.status === SubStatus.ACTIVE) {
        // The subscription has taken effect, and you need to deliver the product.
        const productId = lastSubscriptionStatus.renewalInfo?.productId;
        if (productId) {
          this.setProductInfoStatus(subGroupStatusPayload.subGroupId, productId, lastSubscriptionStatus.status);
        }
        // Before performing the following steps, ensure that the product has been successfully delivered.
      }
      const purchaseOrderPayload = lastSubscriptionStatus.lastPurchaseOrder;
      if (purchaseOrderPayload && purchaseOrderPayload.finishStatus !== FinishStatus.FINISHED) {
        // Send a finishPurchase request to IAP Kit to acknowledge the delivery and complete the purchase.
        this.finishPurchase(purchaseOrderPayload);
      }
    } catch (e) {
      Logger.error(TAG, 'dealPurchaseData json error');
    }
  }

  finishPurchase(purchaseOrder: PurchaseOrderPayload) {
    if (!purchaseOrder.productType) {
      Logger.error(TAG, 'finishPurchase but productType is empty');
      return;
    }
    const finishPurchaseParam: iap.FinishPurchaseParameter = {
      productType: Number(purchaseOrder.productType),
      purchaseToken: purchaseOrder.purchaseToken,
      purchaseOrderId: purchaseOrder.purchaseOrderId,
    };
    iap.finishPurchase(this.context, finishPurchaseParam).then(() => {
      Logger.info(TAG, 'Succeeded in finishing purchase.');
    }).catch((err: BusinessError) => {
      Logger.error(TAG, `Failed to finish purchase. Code is ${err.code}, message is ${err.message}`);
    });
  }
```

**[Result 2: The purchase fails.]**

Upon a purchase failure, check whether the product needs to be delivered again for the scenario where the **code** is [iap.IAPErrorCode.PRODUCT_OWNED](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-iap#iaperrorcode) or [iap.IAPErrorCode.SYSTEM_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-iap#iaperrorcode). For details, please refer to [Subscription Delivery Guarantee](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/iap-delivering-subscriptions#subscription-delivery-guarantee).

```
if (err.code === iap.IAPErrorCode.PRODUCT_OWNED || err.code === iap.IAPErrorCode.SYSTEM_ERROR) {
  // Follow the instructions in the relevant subscription delivery section to check whether the product needs to be redelivered.
  // ...
  // ...
}
```

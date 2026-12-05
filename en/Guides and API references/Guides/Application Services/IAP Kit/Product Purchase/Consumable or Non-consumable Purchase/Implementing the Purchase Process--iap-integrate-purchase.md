---
title: "Implementing the Purchase Process"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/iap-integrate-purchase
fileName: iap-integrate-purchase
lang: en
section: "Guides and API references > Guides > Application Services > IAP Kit > Product Purchase > Consumable or Non-consumable Purchase"
updated: "2026-12-02 11:49:25"
---
# Implementing the Purchase Process

#### Use Cases

People can use in-app purchase to buy either consumables or non-consumables by making a one-time payment. You can choose to offer either consumables, non-consumables, or both, depending on your specific requirements.

Before implementing the consumable or non-consumable purchase capability, you first need to [configure product information](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/iap-config-product). When a user initiates an in-app purchase, the app brings up the checkout screen of IAP Kit, which shows information such as the product name and price, for the user to complete the purchase.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b4/v3/lyG2OMFzQE-E5BLKVR4rYQ/en-us_image_0000002800110400.png?HW-CC-KV=V1&HW-CC-Date=20261205T130500Z&HW-CC-Expire=31536000000&HW-CC-Sign=C263A21F50A98160D8399A129FCAFAC52A6B3A48A8985E34448DE6A20F92CBF5)

#### Promotional Offers

To make consumables and non-consumables more appealing, IAP Kit allows you to configure promotional offers, that is, promotions for specific user groups.

You can tailor promotional activities to specific user groups in certain regions. Before a purchase is made, your app can retrieve promotional information for a particular product. This information is then passed to IAP Kit and displayed to the user during checkout.

- User group-based promotions require the operation of [generating a signed purchase parameter for a promotion](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-server-subscribe-offer-sign) and are applicable only to apps with servers deployed.
- There is no limit on the number of times that a user enjoys user group-based promotions.

#### Constraints

The consumable/non-consumable purchase capability supports phones, tablets, and PCs/2-in-1 devices. Starting from version 5.1.0(18), wearables are supported. Support for TVs is available starting from 5.1.1(19), and for cars starting from 26.0.0.

#### Service Process

The following service process also applies to standalone apps. In a standalone app, the communication between the app server and the app happens on the app side. The interaction between the app server and the IAP server might not be handled.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/91/v3/g74zNvQ1Re6Zlnyvlcjv-g/en-us_image_0000002828550295.png?HW-CC-KV=V1&HW-CC-Date=20261205T130500Z&HW-CC-Expire=31536000000&HW-CC-Sign=D3157B7B1732120B4838546D254B80E860DEBDED52AFB0BD4274DE8BA8498CED)

**Displaying product information:**

1. The app sends a [queryEnvironmentStatus](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-iap#iapqueryenvironmentstatus) request to IAP Kit to check whether the service area to which the currently signed-in HUAWEI ID belongs is supported by IAP Kit.
  If the API returns the error code [1001860054](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-iap#section1001860054-service-area-unsupported-by-iap-kit), the app needs to hide the IAP functions.
2. The app sends a [queryProducts](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-iap#iapqueryproducts) request to IAP Kit to obtain the product information configured in [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html).
3. The app displays the list of products that can be purchased based on the returned product information, including the product name and price.

**Initiating and confirming a purchase:**

1. After a user initiates a purchase, the app sends a purchase request to IAP Kit through [createPurchase](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-iap#iapcreatepurchase) or through the [IAP cashier component](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-cashier-component) (only for TV apps). The request contains information such as the product ID and product type. IAP Kit creates an order and displays the checkout screen.
2. Confirm the purchase result. If the purchase is successful, you can receive the purchase result through the app or app server. The app server is recommended for receiving the purchase result.
  **Method 1: Receive the purchase result through the app.**
  1. IAP Kit returns [PurchaseData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-data-model#purchasedata) containing order information when the user successfully purchases a product.
  2. The app reports [PurchaseData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-data-model#purchasedata) to the app server.
  3. The app server decodes [PurchaseData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-data-model#purchasedata).jwsPurchaseOrder and performs signature verification. (See [JWS Decoding and Signature Verification](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-verifying-signature#jws-decoding-and-signature-verification) for details of signature verification.) After the verification is successful, the app server obtains the JSON string [PurchaseOrderPayload](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-data-model#purchaseorderpayload).
  **Method 2 (Recommended): Receive the purchase result through the app server.**
  1. To improve security, you can enable the [key event notification function](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-key-event-notifications) so that the IAP server sends a key event notification when the user successfully purchases a product.
  2. The app server parses **purchaseToken** and **purchaseOrderId** from NotificationPayload.[NotificationMetaData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-key-event-notifications#notificationmetadata) and queries the latest order information from the IAP server through the [order status query](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-query-order-status) API to further guarantee the order information accuracy.
  3. The IAP server returns the order information [jwsPurchaseOrder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-query-order-status#response-body).
  4. The app server decodes [jwsPurchaseOrder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-query-order-status#response-body) and performs signature verification. (See [JWS Decoding and Signature Verification](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-verifying-signature#jws-decoding-and-signature-verification) for details of signature verification.) After the verification is successful, the app server obtains the JSON string [PurchaseOrderPayload](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-data-model#purchaseorderpayload).

If the purchase fails, ensure that the product can be delivered correctly. For details, please refer to [Delivering a Consumable/Non-consumable Product](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/iap-delivering-products).

**Delivering the product:**

1. The app server processes product delivery once the purchase is confirmed. Check [PurchaseOrderPayload](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-data-model#purchaseorderpayload) for whether relevant products are delivered. If not, deliver them and record the corresponding order information ([PurchaseOrderPayload](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-data-model#purchaseorderpayload)) for subsequent delivery status check.
2. The app queries the order delivery status from the app server.
3. The app server returns the delivery status and order information ([PurchaseOrderPayload](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-data-model#purchaseorderpayload)).
4. After a successful delivery, the app sends a [finishPurchase](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-iap#iapfinishpurchase) request to IAP Kit, notifying the IAP server to update the delivery status and complete the purchase process.
  After the app successfully executes this step, the IAP server marks the purchased product as delivered. If the product is a consumable, the IAP server will reset it to available for purchase. Then, the user can buy it again. If the product is a non-consumable, the user only needs to purchase the product once and then is entitled to it permanently.
  This step can also be performed on the app server. The app server can call the [order delivery acknowledgement](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-confirm-purchase-for-order) API of the IAP server to confirm the delivery and complete the purchase process.
  Ensure that this step is executed only after successful product delivery. Otherwise, the following problem may occur: the IAP server believed the order has been delivered successfully, but the app server has not actually delivered it.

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
  queryEnv(): Promise<number> {
    return new Promise((resolve) => {
      iap.queryEnvironmentStatus(
        this.getUIContext().getHostContext() as common.UIAbilityContext,
        (err: BusinessError) => {
          if (err) {
            // The request failed.
            Logger.error(TAG, `Failed to query environment status. Code is ${err.code}, message is ${err.message}`);
            resolve(err.code);
            return;
          }
          // The request succeeded.
          Logger.info(TAG, 'Succeeded in querying environment status.');
          resolve(0);
        },
      );
    });
  }
```

1. Display the product list.
  The app calls the [queryProducts](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-iap#iapqueryproducts) API to obtain the product information configured in [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html). For a query request, the product IDs must be contained in [QueryProductsParameter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-iap#queryproductsparameter) and **productType** must be set as required.
  Upon a successful API call, IAP Kit will return the list of product information ([Product](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-iap#product)), including the product price, name, and description. Based on the returned [Product](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-iap#product) information, the app shows the list of products available for purchase.
  Each request to [queryProducts](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-iap#iapqueryproducts) can query only one product type, with a limit of up to 200 products. Otherwise, an error will be reported.

```
import { iap } from '@kit.IAPKit';
import { BusinessError } from '@kit.BasicServicesKit';
import { common } from '@kit.AbilityKit';
import Logger from '../common/Logger';
// ...
  queryProducts() {
    const parameter: iap.QueryProductsParameter = {
      productType: iap.ProductType.CONSUMABLE,
      productIds: ['ohos_consume_001'],
    };
    iap.queryProducts(this.getUIContext().getHostContext() as common.UIAbilityContext, parameter).then((result) => {
      Logger.info(TAG, 'Succeeded in querying products.');
      // Display product details.
      this.productInfoArray = result;
      this.showNormalPage();
    }).catch((err: BusinessError) => {
      Logger.error(TAG, `Failed to query products. Code is ${err.code}, message is ${err.message}`);
      // An error occurs during product query.
      this.showFailedPage();
    });
  }
```

#### Initiating a Purchase

After a user initiates a purchase, the app sends a [createPurchase](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-iap#iapcreatepurchase) request to IAP Kit, asking it to show the checkout screen. Alternatively, the app sends a purchase request through the [embedded IAP cashier component](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-cashier-component) (only for TVs). The request parameter [PurchaseParameter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-iap#purchaseparameter) must contain the product ID (valid) configured in [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html) and **productType** must be set as required.

To support the function of purchasing multiple products (consumables only) at a time, add the **quantity** parameter to **PurchaseParameter**. The value of **quantity** ranges from 1 to 10.

During development, you need to control the API call frequency. For details, please refer to [1001860004 API Calls Too Frequent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-iap#section1001860004-api-calls-too-frequent).

```
import { iap } from '@kit.IAPKit';
import { BusinessError } from '@kit.BasicServicesKit';
import { common } from '@kit.AbilityKit';
import Logger from '../common/Logger';
// ...
  createPurchase(id: string, type: iap.ProductType) {
    try {
      const parameter: iap.PurchaseParameter = {
        productId: id,
        productType: type,
        developerPayload: 'test developer payload string.',
      };
      iap.createPurchase(this.getUIContext().getHostContext() as common.UIAbilityContext, parameter)
        .then((data: iap.CreatePurchaseResult) => {
          const msg: string = 'Succeeded in creating purchase.';
          Logger.info(TAG, msg);
          // The purchase succeeded. Process the purchase result.
          this.dealPurchaseData(data.purchaseData);
        })
        .catch((err: BusinessError) => {
          const msg: string = `Failed to create purchase. Code is ${err.code}, message is ${err.message}`;
          Logger.error(TAG, msg);
          // The purchase failed.
          // ...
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
2. Make sure that the delivery is successful before the complete-the-purchase step. In this step, you can request the IAP server's API for [acknowledging the delivery for a consumable, non-consumable, or non-renewable subscription](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-confirm-purchase-for-order) to acknowledge the delivery and complete the purchase process.

The following describes how to receive the purchase result through the app and process the result.

1. Upon a successful purchase, the app receives a [CreatePurchaseResult](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-iap#createpurchaseresult) object, in which [purchaseData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-data-model#purchasedata) contains the purchase result.
2. Decode [purchaseData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-data-model#purchasedata).jwsPurchaseOrder and perform signature verification by referring to [JWS Decoding and Signature Verification](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-verifying-signature#jws-decoding-and-signature-verification). Upon a successful verification, the JSON string [PurchaseOrderPayload](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-data-model#purchaseorderpayload) will be returned. It is recommended that the app send [purchaseData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-data-model#purchasedata) to the app server so that this task can be executed on the app server.
3. After successful signature verification, if [PurchaseOrderPayload](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-data-model#purchaseorderpayload).purchaseOrderRevocationReasonCode is empty, the purchase is successful, and the product can be delivered.
  You are advised to check the product delivery status of the order. If the product is not delivered, deliver it. After the delivery is successful, record relevant information such as [PurchaseOrderPayload](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-data-model#purchaseorderpayload) for subsequent check.
4. Complete the purchase.
  After a successful delivery, the app sends a [finishPurchase](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-iap#iapfinishpurchase) request to acknowledge the delivery, notifying the IAP server to update the delivery status and complete the purchase process. **productType**, **purchaseToken**, and **purchaseOrderId** in [PurchaseOrderPayload](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-data-model#purchaseorderpayload) must be passed to [FinishPurchaseParameter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-iap#finishpurchaseparameter) in the [finishPurchase](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-iap#iapfinishpurchase) request.
  After the app successfully executes this step, the IAP server marks the purchased product as delivered. If the product is a consumable, the IAP server will reset it to available for purchase. Then, the user can buy it again. If the product is a non-consumable, the user only needs to purchase the product once and then is entitled to it permanently.
  JWSUtil is a custom class. For details, see [Sample Code](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/iap-dev-guide#sample-code).

```
import { iap } from '@kit.IAPKit';
import { BusinessError } from '@kit.BasicServicesKit';
import { common } from '@kit.AbilityKit';
import Logger from '../common/Logger';
import { JWSUtil } from '../common/JWSUtil';
import { FinishStatus, PurchaseData, PurchaseOrderPayload } from '../common/IapDataModel';
// ...
  async dealPurchaseData(purchaseData: string) {
    try {
      // You are advised to send purchaseData to your app server for signature verification.
      const jwsPurchaseOrder = (JSON.parse(purchaseData) as PurchaseData).jwsPurchaseOrder;
      if (!jwsPurchaseOrder) {
        Logger.error(TAG, 'dealPurchaseData, jwsPurchaseOrder invalid');
        return;
      }
      // Decode jwsPurchaseOrder and verify the signature.
      const purchaseOrderStr = JWSUtil.decodeJwsObj(jwsPurchaseOrder);
      // Customize the PurchaseOrderPayload class. Check PurchaseOrderPayload for the information included in this class.
      const purchaseOrderPayload = JSON.parse(purchaseOrderStr) as PurchaseOrderPayload;
      // If the verification is successful, deliver the product.
      // ...
      // After the delivery is successful, send a finishPurchase request to IAP Kit to acknowledge the delivery and complete the purchase.
      if (purchaseOrderPayload && purchaseOrderPayload.finishStatus !== FinishStatus.FINISHED) {
        await this.finishPurchase(purchaseOrderPayload);
      }
    } catch (e) {
      Logger.error(TAG, 'dealPurchaseData json error');
    }
  }

  async finishPurchase(purchaseOrder: PurchaseOrderPayload) {
    if (!purchaseOrder.productType) {
      Logger.error(TAG, 'finishPurchase but productType is empty');
      return;
    }
    this.purchaseOrderId = purchaseOrder.purchaseOrderId;
    const finishPurchaseParam: iap.FinishPurchaseParameter = {
      productType: Number(purchaseOrder.productType),
      purchaseToken: purchaseOrder.purchaseToken,
      purchaseOrderId: purchaseOrder.purchaseOrderId,
    };
    await iap.finishPurchase(this.context, finishPurchaseParam).then(() => {
      Logger.info(TAG, 'Succeeded in finishing purchase.');
    }).catch((err: BusinessError) => {
      Logger.error(TAG, `Failed to finish purchase. Code is ${err.code}, message is ${err.message}`);
    });
  }
```

**[Result 2: The purchase fails.]**

Upon a purchase failure, check whether the product needs to be delivered again for the scenario where the **code** is [iap.IAPErrorCode.PRODUCT_OWNED](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-iap#iaperrorcode) or [iap.IAPErrorCode.SYSTEM_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-iap#iaperrorcode). For details, please refer to [Delivering a Consumable/Non-consumable Product](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/iap-delivering-products).

```
if (err.code === iap.IAPErrorCode.PRODUCT_OWNED || err.code === iap.IAPErrorCode.SYSTEM_ERROR) {
  // Follow the instructions in the relevant product delivery section to check whether the product needs to be redelivered.
  // ...
  // ...
}
```

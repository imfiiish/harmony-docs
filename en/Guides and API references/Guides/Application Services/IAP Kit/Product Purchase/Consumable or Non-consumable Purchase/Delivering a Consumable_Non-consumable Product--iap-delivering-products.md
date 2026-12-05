---
title: "Delivering a Consumable/Non-consumable Product"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/iap-delivering-products
fileName: iap-delivering-products
lang: en
section: "Guides and API references > Guides > Application Services > IAP Kit > Product Purchase > Consumable or Non-consumable Purchase"
updated: "2026-12-02 11:49:31"
---
# Delivering a Consumable/Non-consumable Product

#### Use Cases

After receiving the result indicating that a user has successfully purchased a consumable or non-consumable, your app needs to deliver the product. After the delivery, your app acknowledges the delivery with IAP Kit to complete the purchase process. For details, see [Implementing the Purchase Process](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/iap-integrate-purchase). In addition, the following processing is needed to guarantee successful product delivery:

- If your app offers consumables, make sure it delivers the consumables according to the instructions in [Order Delivery Guarantee](#order-delivery-guarantee).
- For non-consumables within a standalone app, deliver them according to the instructions in [Non-consumable Delivery Guarantee (For Standalone Apps Only)](#non-consumable-delivery-guarantee-for-standalone-apps-only). In other scenarios, non-consumables should be delivered according to the instructions in [Order Delivery Guarantee](#order-delivery-guarantee).

#### Order Delivery Guarantee

Your app needs to deliver the product purchased by a user in time. In real-world applications, unexpected events such as network errors or process terminations can prevent the app from knowing whether a user's payment was successful. This can lead to failures in delivering products to users, a phenomenon known as "order loss." To ensure that products are delivered successfully, it is necessary to check for any undelivered items in a user's order in the following situations:

1. The app is launching.
2. [iap.IAPErrorCode.PRODUCT_OWNED](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-iap#iaperrorcode) or [iap.IAPErrorCode.SYSTEM_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-iap#iaperrorcode) is returned upon a purchase request ([createPurchase](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-iap#iapcreatepurchase)).

If there are any undelivered items, deliver them. Then, acknowledge the delivery with IAP Kit to complete the purchase.

#### Service Process

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7e/v3/RwHIMgAqSUKruFz6XQhCMQ/en-us_image_0000002828670225.png?HW-CC-KV=V1&HW-CC-Date=20261205T130500Z&HW-CC-Expire=31536000000&HW-CC-Sign=71DF2D0B66567C9228A67ECFA418CC9ECFE5F2C99C848E2FBD0D29DACBA4B2CF)

1. The app sends a [queryPurchases](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-iap#iapquerypurchases) request to IAP Kit to obtain the information about purchased products for which the delivery is not acknowledged.
2. IAP Kit returns the [PurchaseData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-data-model#purchasedata) list. [PurchaseData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-data-model#purchasedata) is a JWS string that contains the relevant order information.
3. The app reports the [PurchaseData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-data-model#purchasedata) list to the app server.
4. The app server decodes [PurchaseData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-data-model#purchasedata).jwsPurchaseOrder and performs signature verification. (See [JWS decoding and signature verification](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-verifying-signature#jws-decoding-and-signature-verification) for details of signature verification.) After the verification is successful, the app server obtains the JSON string [PurchaseOrderPayload](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-data-model#purchaseorderpayload).
5. The app server processes product delivery. Check whether relevant products are delivered based on [PurchaseOrderPayload](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-data-model#purchaseorderpayload). If not, deliver them and record the corresponding order information ([PurchaseOrderPayload](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-data-model#purchaseorderpayload)).
6. The app queries the order delivery status from the app server.
7. The app server returns the delivery status and order information ([PurchaseOrderPayload](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-data-model#purchaseorderpayload)).
8. After a successful delivery, the app sends a [finishPurchase](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-iap#iapfinishpurchase) request to IAP Kit, notifying the IAP server to update the delivery status and complete the purchase process. After the app successfully executes [finishPurchase](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-iap#iapfinishpurchase), the IAP server marks the purchased products as delivered. This step can also be performed on the app server. The app server can call the [order delivery acknowledgement](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-confirm-purchase-for-order) API of the IAP server to confirm the delivery and complete the purchase process.
  - If the product is a consumable, the IAP server will reset it to available for purchase. Then, the user can buy it again. If this step is not performed, the user cannot purchase it again.
  - Ensure that this step is executed only after successful product delivery. Otherwise, the following problem may occur: the IAP server believed the order has been delivered successfully, but the app server has not actually delivered it.

#### Development Procedure

1. The app sends a [queryPurchases](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-iap#iapquerypurchases) request to IAP Kit to obtain the information about purchased products for which the delivery is not acknowledged.
  Specify **productType** and **queryType** to [iap.PurchaseQueryType.UNFINISHED](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-iap#purchasequerytype) in the request parameter [QueryPurchasesParameter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-iap#querypurchasesparameter). When the API request is successful, IAP Kit returns a [QueryPurchaseResult](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-iap#querypurchaseresult) object. It contains a list of [PurchaseData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-data-model#purchasedata) that contains order information.
2. Decode [purchaseData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-data-model#purchasedata).jwsPurchaseOrder and perform signature verification by referring to [JWS Decoding and Signature Verification](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-verifying-signature#jws-decoding-and-signature-verification). It is recommended that the app send [purchaseData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-data-model#purchasedata) to the app server so that this task can be executed on the app server.
3. After the verification is successful, the app server obtains the JSON string [PurchaseOrderPayload](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-data-model#purchaseorderpayload). If [PurchaseOrderPayload](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-data-model#purchaseorderpayload).purchaseOrderRevocationReasonCode is empty, the purchase is successful and the app needs to redeliver the product.
  You are advised to check the product delivery status of the order. If the product is not delivered, deliver it. After the delivery is successful, record relevant information such as [PurchaseOrderPayload](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-data-model#purchaseorderpayload) for subsequent check.
  If your app supports the function of [purchasing](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/iap-integrate-purchase#initiating-a-purchase) consumables in batches, it is necessary to check whether the number of consumables purchased is the same as the value of [PurchaseOrderPayload](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-data-model#purchaseorderpayload).quantity.
4. After a successful delivery, the app calls the [finishPurchase](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-iap#iapfinishpurchase) API to acknowledge the delivery, telling the IAP server to update the delivery status and complete the purchase process.
  **productType**, **purchaseToken**, and **purchaseOrderId** in [PurchaseOrderPayload](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-data-model#purchaseorderpayload) must be passed in the request parameter [FinishPurchaseParameter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-iap#finishpurchaseparameter).
  After the request is successful, the IAP server marks the product as delivered. If the product is a consumable, the IAP server will reset it to available for purchase. Then, the user can buy it again. If the product is a non-consumable, the user only needs to purchase the product once and then is entitled to it permanently.
  JWSUtil is a custom class. For details, see [Sample Code](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/iap-dev-guide#sample-code).

```
import { iap } from '@kit.IAPKit';
import { BusinessError } from '@kit.BasicServicesKit';
import { common } from '@kit.AbilityKit';
import Logger from '../common/Logger';
import { JWSUtil } from '../common/JWSUtil';
import { FinishStatus, PurchaseData, PurchaseOrderPayload } from '../common/IapDataModel';
// ...
  async queryPurchases(): Promise<void> {
    return new Promise<void>((resolve) => {
      const param: iap.QueryPurchasesParameter = {
        // iap.ProductType.CONSUMABLE: consumable
        // iap.ProductType.NONCONSUMABLE: non-consumable
        productType: iap.ProductType.CONSUMABLE,
        queryType: iap.PurchaseQueryType.UNFINISHED,
      };
      iap.queryPurchases(this.context, param).then((res: iap.QueryPurchaseResult) => {
        Logger.info(TAG, 'Succeeded in querying purchases.');
        const purchaseDataList: string[] = res.purchaseDataList;
        if (purchaseDataList === undefined || purchaseDataList.length <= 0) {
          Logger.info(TAG, 'queryPurchases, purchaseDataList empty');
          resolve();
          return;
        }
        for (let i = 0; i < purchaseDataList.length; i++) {
          this.dealPurchaseData(purchaseDataList[i]);
        }
        resolve();
      }).catch((err: BusinessError) => {
        Logger.error(TAG, `Failed to query purchases. Code is ${err.code}, message is ${err.message}`);
        resolve();
      });
    });
  }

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

#### Non-consumable Delivery Guarantee (For Standalone Apps Only)

After a user purchases a non-consumable, they will own it permanently, and it will not be depleted by use.

Obtain information about non-consumables already purchased and deliver them in the following scenarios:

1. The app is launching.
2. [iap.IAPErrorCode.PRODUCT_OWNED](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-iap#iaperrorcode) or [iap.IAPErrorCode.SYSTEM_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-iap#iaperrorcode) is returned upon a purchase request ([createPurchase](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-iap#iapcreatepurchase)).

To safeguard user entitlements in scenarios such as app reinstallation or installation on a new device, the app must initiate a [queryPurchases](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-iap#iapquerypurchases) request to IAP Kit upon first launch. This request retrieves the user's previously purchased non-consumables to restore their entitlements.

#### Development Procedure

1. The app sends a [queryPurchases](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-iap#iapquerypurchases) request to IAP Kit to obtain the order status of non-consumables purchased by a user.
  Set **productType** to [iap.ProductType.NONCONSUMABLE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-iap#producttype) and **queryType** to [iap.PurchaseQueryType.CURRENT_ENTITLEMENT](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-iap#purchasequerytype) in the request parameter [QueryPurchasesParameter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-iap#querypurchasesparameter). When the API request is successful, IAP Kit returns a [QueryPurchaseResult](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-iap#querypurchaseresult) object. It contains a list of [PurchaseData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-data-model#purchasedata) that contains order information.
2. Decode each [PurchaseData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-data-model#purchasedata).jwsPurchaseOrder and perform signature verification by referring to [JWS Decoding and Signature Verification](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-verifying-signature#jws-decoding-and-signature-verification).
3. If the verification is successful, the JSON string [PurchaseOrderPayload](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-data-model#purchaseorderpayload) will be returned, and relevant non-consumables should be delivered.
4. After a successful delivery, the app calls the [finishPurchase](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-iap#iapfinishpurchase) API to acknowledge the delivery, telling the IAP server to update the delivery status and complete the purchase process.
  **productType**, **purchaseToken**, and **purchaseOrderId** in [PurchaseOrderPayload](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-data-model#purchaseorderpayload) must be passed in the request parameter [FinishPurchaseParameter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-iap#finishpurchaseparameter).
  After the request is successful, the IAP server marks the product as delivered. If the product is a non-consumable, the user only needs to purchase the product once and then is entitled to it permanently.
  JWSUtil is a custom class. For details, see [Sample Code](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/iap-dev-guide#sample-code).

```
import { iap } from '@kit.IAPKit';
import { BusinessError } from '@kit.BasicServicesKit';
import { common } from '@kit.AbilityKit';
import { JWSUtil } from '../common/JWSUtil';
import Logger from '../common/Logger';
import { FinishStatus, PurchaseData, PurchaseOrderPayload } from '../common/IapDataModel';
// ...
  queryPurchases(): Promise<void> {
    return new Promise<void>((resolve) => {
      const param: iap.QueryPurchasesParameter = {
        productType: iap.ProductType.NONCONSUMABLE,
        queryType: iap.PurchaseQueryType.CURRENT_ENTITLEMENT,
      };
      iap.queryPurchases(this.context, param).then((res: iap.QueryPurchaseResult) => {
        Logger.info(TAG, 'Succeeded in querying purchases.');
        const purchaseDataList: string[] = res.purchaseDataList;
        if (purchaseDataList === undefined || purchaseDataList.length <= 0) {
          Logger.info(TAG, 'queryPurchases, purchaseDataList empty');
          resolve();
          return;
        }
        for (let i = 0; i < purchaseDataList.length; i++) {
          this.dealPurchaseData(purchaseDataList[i]);
        }
        resolve();
      }).catch((err: BusinessError) => {
        Logger.error(TAG, `Failed to query purchases. Code is ${err.code}, message is ${err.message}`);
        resolve();
      }).finally(() => {
        this.showNormalPage();
      });
    });
  }

  dealPurchaseData(purchaseData: string) {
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
      if (!purchaseOrderPayload) {
        Logger.error(TAG, 'dealPurchaseData, purchaseOrderPayload invalid');
        return;
      }
      // If the verification is successful, deliver the product.
      this.setProductInfoConsume(purchaseOrderPayload.productId, true);
      // After the delivery is successful, send a finishPurchase request to IAP Kit to acknowledge the delivery and complete the purchase.
      if (purchaseOrderPayload && purchaseOrderPayload.finishStatus !== FinishStatus.FINISHED) {
        this.finishPurchase(purchaseOrderPayload);
      }
    } catch (e) {
      Logger.error(TAG, 'dealPurchaseData json error');
    }
  }

  finishPurchase(purchaseOrder: PurchaseOrderPayload) {
    Logger.info(TAG, 'finishPurchase begin');
    if (!purchaseOrder.productType) {
      Logger.error(TAG, 'finishPurchase but productType is empty');
      return;
    }
    const finishPurchaseParam: iap.FinishPurchaseParameter = {
      productType: Number(purchaseOrder.productType),
      purchaseToken: purchaseOrder.purchaseToken,
      purchaseOrderId: purchaseOrder.purchaseOrderId,
    };
    iap.finishPurchase(this.getUIContext().getHostContext() as common.UIAbilityContext, finishPurchaseParam,
      (err: BusinessError) => {
        if (err) {
          // The request failed.
          Logger.error(TAG, `Failed to finish purchase. Code is ${err.code}, message is ${err.message}`);
          return;
        }
        // The request succeeded.
        Logger.info(TAG, 'Succeeded in finishing purchase.');
      });
  }
```

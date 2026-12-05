---
title: "Delivering a Non-renewable Subscription Product"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/iap-delivering-nonrenewable
fileName: iap-delivering-nonrenewable
lang: en
section: "Guides and API references > Guides > Application Services > IAP Kit > Product Purchase > Non-renewable Subscription Purchase"
updated: "2026-12-02 11:49:32"
---
# Delivering a Non-renewable Subscription Product

#### Use Cases

Your app needs to deliver the product purchased by a user in time. In real-world applications, unexpected events such as network errors or process terminations can prevent the app from knowing whether a user's payment was successful. This can lead to failures in delivering products to users, a phenomenon known as "order loss." To ensure that products are delivered successfully, it is necessary to check for any undelivered items in a user's order in the following situations:

1. The app is launching.
2. [iap.IAPErrorCode.PRODUCT_OWNED](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-iap#iaperrorcode) or [iap.IAPErrorCode.SYSTEM_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-iap#iaperrorcode) is returned upon a purchase request ([createPurchase](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-iap#iapcreatepurchase)).

If there are any undelivered items, deliver them. Then, acknowledge the delivery with IAP Kit to complete the purchase.

#### Service Process

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6d/v3/xRAH9l9EQACvbtSRhLdgUg/en-us_image_0000002828670231.png?HW-CC-KV=V1&HW-CC-Date=20261205T130500Z&HW-CC-Expire=31536000000&HW-CC-Sign=94934DB30FE9BBCCAA530EA7C8290C4D12E3203D66A1BB3534C0644F8712DA94)

1. The app sends a [queryPurchases](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-iap#iapquerypurchases) request to IAP Kit to obtain the information about purchased products for which the delivery is not acknowledged.
2. IAP Kit returns the [PurchaseData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-data-model#purchasedata) list. [PurchaseData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-data-model#purchasedata) is a JWS string that contains the relevant order information.
3. The app reports the [PurchaseData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-data-model#purchasedata) list to the app server.
4. The app server decodes [PurchaseData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-data-model#purchasedata).jwsPurchaseOrder and performs signature verification. (See [JWS decoding and signature verification](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-verifying-signature#jws-decoding-and-signature-verification) for details of signature verification.) After the verification is successful, the app server obtains the JSON string [PurchaseOrderPayload](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-data-model#purchaseorderpayload).
5. The app server processes product delivery. Check whether relevant products are delivered based on [PurchaseOrderPayload](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-data-model#purchaseorderpayload). If not, deliver them and record the corresponding order information ([PurchaseOrderPayload](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-data-model#purchaseorderpayload)).
6. The app queries the order delivery status from the app server.
7. The app server returns the delivery status and order information ([PurchaseOrderPayload](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-data-model#purchaseorderpayload)).
8. After a successful delivery, the app sends a [finishPurchase](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-iap#iapfinishpurchase) request to IAP Kit, notifying the IAP server to update the delivery status and complete the purchase process. After the app successfully executes [finishPurchase](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-iap#iapfinishpurchase), the IAP server marks the purchased products as delivered. This step can also be performed on the app server. The app server can call the [order delivery acknowledgement](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-confirm-purchase-for-order) API of the IAP server to confirm the delivery and complete the purchase process.
  - If this step is not performed for non-renewable subscriptions, the user cannot purchase the subscriptions again.
  - Ensure that this step is executed only after successful product delivery. Otherwise, the following problem may occur: the IAP server believed the order has been delivered successfully, but the app server has not actually delivered it.

#### Development Procedure

1. The app sends a [queryPurchases](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-iap#iapquerypurchases) request to IAP Kit to obtain the data of the non-renewable subscriptions that are purchased but not delivered.
  Set **productType** to **NONRENEWABLE** and **queryType** to [iap.PurchaseQueryType.UNFINISHED](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-iap#purchasequerytype) in the request parameter [QueryPurchasesParameter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-iap#querypurchasesparameter). When the API request is successful, IAP Kit returns a [QueryPurchaseResult](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-iap#querypurchaseresult) object. It contains a list of [PurchaseData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-data-model#purchasedata) that contains order information.
2. Decode [purchaseData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-data-model#purchasedata).jwsPurchaseOrder and perform signature verification by referring to [JWS Decoding and Signature Verification](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-verifying-signature#jws-decoding-and-signature-verification). It is recommended that the app send [purchaseData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-data-model#purchasedata) to the app server so that this task can be executed on the app server.
3. After the verification is successful, the app server obtains the JSON string [PurchaseOrderPayload](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-data-model#purchaseorderpayload). If [PurchaseOrderPayload](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-data-model#purchaseorderpayload).purchaseOrderRevocationReasonCode is empty, the purchase is successful and the app needs to redeliver the product.
  You are advised to check the product delivery status of the order. If the product is not delivered, deliver it. After the delivery is successful, record relevant information such as [PurchaseOrderPayload](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-data-model#purchaseorderpayload) for subsequent check.
  If your app supports the function of [purchasing](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/iap-integrate-nonrenewable#initiating-a-purchase) non-renewable subscriptions in batches, it is necessary to check whether the number of subscriptions purchased is the same as the value of [PurchaseOrderPayload](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-data-model#purchaseorderpayload).quantity.
4. After a successful delivery, the app calls the [finishPurchase](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-iap#iapfinishpurchase) API to acknowledge the delivery, telling the IAP server to update the delivery status and complete the purchase process.
  **productType**, **purchaseToken**, and **purchaseOrderId** in [PurchaseOrderPayload](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-data-model#purchaseorderpayload) must be passed in the request parameter [FinishPurchaseParameter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-iap#finishpurchaseparameter).
  After the request is successful, the IAP server marks the product as delivered.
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
      const parameter: iap.QueryPurchasesParameter = {
        productType: iap.ProductType.NONRENEWABLE,
        queryType: iap.PurchaseQueryType.UNFINISHED,
      };
      iap.queryPurchases(this.context, parameter, (err: BusinessError, data: iap.QueryPurchaseResult) => {
        if (err) {
          Logger.error(TAG, `Failed to query purchases. Code is ${err.code}, message is ${err.message}`);
          resolve();
          return;
        }
        Logger.info(TAG, 'Succeeded in querying purchases.');
        const purchaseDataList: string[] = data.purchaseDataList;
        if (purchaseDataList === undefined || purchaseDataList.length <= 0) {
          Logger.info(TAG, 'queryPurchases, purchaseDataList empty');
          resolve();
          return;
        }
        for (let i = 0; i < purchaseDataList.length; i++) {
          this.dealPurchaseData(purchaseDataList[i]);
        }
        resolve();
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
      // If the verification is successful, deliver the product.
      // ...
      // After the delivery is successful, send a finishPurchase request to IAP Kit to acknowledge the delivery and complete the purchase.
      if (purchaseOrderPayload && purchaseOrderPayload.finishStatus !== FinishStatus.FINISHED) {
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
      purchaseOrderId: purchaseOrder.purchaseOrderId
    };
    iap.finishPurchase(this.context, finishPurchaseParam).then(() => {
      Logger.info(TAG, 'Succeeded in finishing purchase.');
    }).catch((err: BusinessError) => {
      Logger.error(TAG, `Failed to finish purchase. Code is ${err.code}, message is ${err.message}`);
    });
  }
```

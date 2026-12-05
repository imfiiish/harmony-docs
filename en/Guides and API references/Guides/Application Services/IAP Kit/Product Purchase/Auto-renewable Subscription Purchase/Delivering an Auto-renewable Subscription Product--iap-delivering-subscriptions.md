---
title: "Delivering an Auto-renewable Subscription Product"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/iap-delivering-subscriptions
fileName: iap-delivering-subscriptions
lang: en
section: "Guides and API references > Guides > Application Services > IAP Kit > Product Purchase > Auto-renewable Subscription Purchase"
updated: "2026-12-02 11:49:36"
---
# Delivering an Auto-renewable Subscription Product

#### Product Delivery for an Active Subscription

#### Use Cases

After a user purchases an auto-renewable subscription and the subscription has taken effect, your app should provide the user with access to requested services in time.

When the app starts, obtain the list of active subscriptions and process the service delivery of these subscriptions. You are advised to check the service delivery status of the subscription. If the service is not delivered, deliver it. After the services is delivered, notify the IAP server about the delivery to complete the purchase process.

It is recommended that user services be associated with subscription status for standalone apps. The user will be entitled to access relevant services as long as the subscription is active.

#### Service Process

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2c/v3/TIHF48oxQkWHCT4BOvDL4g/en-us_image_0000002828670229.png?HW-CC-KV=V1&HW-CC-Date=20261205T130500Z&HW-CC-Expire=31536000000&HW-CC-Sign=6FEFAC918567686EEC3AD6281E84CE39D1744F049C5D1D3C1F2566F7EAEF4C58)

1. The app sends a [queryPurchases](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-iap#iapquerypurchases) request to IAP Kit to obtain the list of active subscriptions.
2. IAP Kit returns the [PurchaseData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-data-model#purchasedata) list. [PurchaseData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-data-model#purchasedata) is a JWS string that contains the relevant subscription information.
3. The app reports the [PurchaseData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-data-model#purchasedata) list to the app server.
4. The app server decodes [PurchaseData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-data-model#purchasedata).jwsSubscriptionStatus and performs signature verification by referring to [JWS Decoding and Signature Verification](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-verifying-signature#jws-decoding-and-signature-verification). Upon a successful verification, the JSON string [SubGroupStatusPayload](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-data-model#subgroupstatuspayload) will be returned.
5. The app server processes product delivery. Check [SubGroupStatusPayload](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-data-model#subgroupstatuspayload).lastSubscriptionStatus.lastPurchaseOrder for whether the products are delivered. If not, deliver them and record the corresponding order information ([PurchaseOrderPayload](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-data-model#purchaseorderpayload)).
  It is recommended that user services be associated with subscription status for standalone apps. The user will be entitled to access relevant services as long as the subscription is active.
6. The app queries the order delivery status from the app server.
7. The app server returns the delivery status and order information ([PurchaseOrderPayload](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-data-model#purchaseorderpayload)).
8. After a successful delivery, the app sends a [finishPurchase](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-iap#iapfinishpurchase) request to IAP Kit, notifying the IAP server to update the delivery status and complete the purchase process. After the app successfully executes [finishPurchase](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-iap#iapfinishpurchase), the IAP server marks the purchased products as delivered. This step can also be performed on the app server. The app server can call the IAP server's API for [Acknowledging the Delivery for a Subscription](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-confirm-purchase-for-sub) to acknowledge the delivery and complete the purchase process.
  If this step is not performed for auto-renewable subscriptions, the subscription renewal will fail, and subscriptions in the same subscription group will fail to be switched.

#### Development Procedure

1. The app sends a [queryPurchases](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-iap#iapquerypurchases) request to IAP Kit to obtain the list of active subscriptions.
  Set **productType** to [iap.ProductType.AUTORENEWABLE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-iap#producttype) and **queryType** to [iap.PurchaseQueryType.CURRENT_ENTITLEMENT](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-iap#purchasequerytype) in the request parameter [QueryPurchasesParameter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-iap#querypurchasesparameter). When the API request is successful, IAP Kit returns a [QueryPurchaseResult](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-iap#querypurchaseresult) object. It contains a list of [PurchaseData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-data-model#purchasedata) that contains subscription information.
2. Verify the order information. Decode [purchaseData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-data-model#purchasedata).jwsSubscriptionStatus and perform signature verification by referring to [JWS Decoding and Signature Verification](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-verifying-signature#jws-decoding-and-signature-verification). Upon a successful verification, the JSON string [SubGroupStatusPayload](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-data-model#subgroupstatuspayload) will be returned. It is recommended that the app send [purchaseData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-data-model#purchasedata) to the app server so that this task can be executed on the app server.
  To improve security, parse **purchaseToken** and **purchaseOrderId** from [SubGroupStatusPayload](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-data-model#subgroupstatuspayload).lastSubscriptionStatus.lastPurchaseOrder and query the latest subscription information from the IAP server through the API described in [Querying the Subscription Status](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-query-subscription-status) to further confirm the subscription information accuracy.
3. Display the subscription status.
  - If the value of SubGroupStatusPayload.lastSubscriptionStatus.status is 1, the subscription is active.
  - If the value of SubGroupStatusPayload.lastSubscriptionStatus.status is 1 and the value of SubGroupStatusPayload.lastSubscriptionStatus.renewalInfo.autoRenewStatusCode is 1, the subscription is in auto-renewable state. Products in this state can no longer be purchased. All related purchase entry points must be disabled.
4. Deliver the product. Obtain [SubGroupStatusPayload](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-data-model#subgroupstatuspayload).lastSubscriptionStatus.lastPurchaseOrder (marked as [PurchaseOrderPayload](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-data-model#purchaseorderpayload) below) and deliver the product.
  Check the product delivery status of the order. If the product is not delivered, deliver it. After the delivery is successful, record relevant information such as [PurchaseOrderPayload](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-data-model#purchaseorderpayload) for subsequent check.
  It is recommended that user services be associated with subscription status for standalone apps. The user will be entitled to access relevant services as long as the subscription is active.
5. If the value of [PurchaseOrderPayload](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-data-model#purchaseorderpayload).finishStatus is not **1** after service delivery, the app sends a [finishPurchase](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-iap#iapfinishpurchase) request to acknowledge the delivery and complete the purchase process.
  **productType**, **purchaseToken**, and **purchaseOrderId** in [PurchaseOrderPayload](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-data-model#purchaseorderpayload) must be passed in the request parameter [FinishPurchaseParameter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-iap#finishpurchaseparameter). After the request is successful, the IAP server marks the product as delivered.
  This step can also be performed on the app server. The app server can call the IAP server's API for [Acknowledging the Delivery for a Subscription](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-confirm-purchase-for-sub) to acknowledge the delivery and complete the purchase process.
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
    await this.queryPurchases(iap.PurchaseQueryType.CURRENT_ENTITLEMENT);
    // ...
  queryPurchases(queryType: iap.PurchaseQueryType): Promise<void> {
    return new Promise<void>((resolve) => {
      const param: iap.QueryPurchasesParameter = {
        productType: iap.ProductType.AUTORENEWABLE,
        queryType: queryType,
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

#### Subscription Delivery Guarantee

After a subscription is successfully purchased or renewed, your app should provide the user with access to requested services in time. In real-world applications, unexpected events such as network errors can prevent the app from knowing whether a user's payment was successful. This can lead to failures in delivering services to users, a phenomenon known as "order loss."

To ensure service delivery, check whether the user has purchased a product for which the delivery is not acknowledged when [iap.IAPErrorCode.PRODUCT_OWNED](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-iap#iaperrorcode) or [iap.IAPErrorCode.SYSTEM_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-iap#iaperrorcode) is returned in the [createPurchase](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-iap#iapcreatepurchase) request. If so, deliver relevant services and acknowledge the delivery with IAP Kit to complete the purchase.

#### Service Process

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f0/v3/LOXhDkbUT1a6mwFSfM5IHg/en-us_image_0000002800270338.png?HW-CC-KV=V1&HW-CC-Date=20261205T130500Z&HW-CC-Expire=31536000000&HW-CC-Sign=3AF34B29F84FF0E75D64E1F75FFA6EE056B696AD53768280DCB50BE98323E0E7)

1. The app sends a [queryPurchases](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-iap#iapquerypurchases) request to IAP Kit to obtain the information about purchased subscriptions for which the delivery is not acknowledged.
2. IAP Kit returns the [PurchaseData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-data-model#purchasedata) list. [PurchaseData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-data-model#purchasedata) is a JWS string that contains the relevant subscription information.
3. The app reports the [PurchaseData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-data-model#purchasedata) list to the app server.
4. The app server decodes [PurchaseData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-data-model#purchasedata).jwsSubscriptionStatus and performs signature verification by referring to [JWS Decoding and Signature Verification](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-verifying-signature#jws-decoding-and-signature-verification). Upon a successful verification, the JSON string [SubGroupStatusPayload](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-data-model#subgroupstatuspayload) will be returned.
5. The app server processes product delivery. Check [SubGroupStatusPayload](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-data-model#subgroupstatuspayload).lastSubscriptionStatus.lastPurchaseOrder for whether the products are delivered. If not, deliver them and record the corresponding order information ([PurchaseOrderPayload](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-data-model#purchaseorderpayload)).
  It is recommended that user services be associated with subscription status for standalone apps. The user will be entitled to access relevant services as long as the subscription is active.
6. The app queries the order delivery status from the app server.
7. The app server returns the delivery status and order information ([PurchaseOrderPayload](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-data-model#purchaseorderpayload)).
8. After a successful delivery, the app sends a [finishPurchase](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-iap#iapfinishpurchase) request to IAP Kit, notifying the IAP server to update the delivery status and complete the purchase process. After the app successfully executes [finishPurchase](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-iap#iapfinishpurchase), the IAP server marks the purchased products as delivered. This step can also be performed on the app server. The app server can call the IAP server's API for [Acknowledging the Delivery for a Subscription](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-confirm-purchase-for-sub) to acknowledge the delivery and complete the purchase process.
  If this step is not performed for auto-renewable subscriptions, the subscription renewal will fail, and subscriptions in the same subscription group will fail to be switched.

#### Development Procedure

1. The app sends a [queryPurchases](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-iap#iapquerypurchases) request to IAP Kit to obtain the information about purchased subscriptions for which the delivery is not acknowledged.
  Set **productType** to [iap.ProductType.AUTORENEWABLE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-iap#producttype) and **queryType** to [iap.PurchaseQueryType.UNFINISHED](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-iap#purchasequerytype) in the request parameter [QueryPurchasesParameter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-iap#querypurchasesparameter). When the API request is successful, IAP Kit returns a [QueryPurchaseResult](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-iap#querypurchaseresult) object. It contains a list of [PurchaseData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-data-model#purchasedata) that contains subscription information.
2. Verify the order information. Decode [purchaseData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-data-model#purchasedata).jwsSubscriptionStatus and perform signature verification by referring to [JWS Decoding and Signature Verification](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-verifying-signature#jws-decoding-and-signature-verification). Upon a successful verification, the JSON string [SubGroupStatusPayload](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-data-model#subgroupstatuspayload) will be returned. It is recommended that the app send [purchaseData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-data-model#purchasedata) to the app server so that this task can be executed on the app server.
  To improve security, parse **purchaseToken** and **purchaseOrderId** from [SubGroupStatusPayload](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-data-model#subgroupstatuspayload).lastSubscriptionStatus.lastPurchaseOrder and query the latest subscription information from the IAP server through the API described in [Querying the Subscription Status](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-query-subscription-status) to further confirm the subscription information accuracy.
3. Process product delivery.
  If the value of **SubGroupStatusPayload.lastSubscriptionStatus.status** is **1**, the subscription is in effect. Process the product delivery for the active subscription. You are advised to check the product delivery status of the order. If the product is not delivered, deliver it. After the delivery is successful, record relevant information such as [PurchaseOrderPayload](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-data-model#purchaseorderpayload) for subsequent check.
  It is recommended that user services be associated with subscription status for standalone apps. The user will be entitled to access relevant services as long as the subscription is active.
4. If the value of **PurchaseOrderPayload.finishStatus** is not **1** after service delivery, the app sends a [finishPurchase](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-iap#iapfinishpurchase) request to acknowledge the delivery and complete the purchase process.
  **productType**, **purchaseToken**, and **purchaseOrderId** in [PurchaseOrderPayload](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-data-model#purchaseorderpayload) must be passed in the request parameter [FinishPurchaseParameter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-iap#finishpurchaseparameter). After the request is successful, the IAP server marks the product as delivered.
  This step can also be performed on the app server. The app server can call the IAP server's API for [Acknowledging the Delivery for a Subscription](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-confirm-purchase-for-sub) to acknowledge the delivery and complete the purchase process.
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
  queryPurchases(queryType: iap.PurchaseQueryType): Promise<void> {
    return new Promise<void>((resolve) => {
      const param: iap.QueryPurchasesParameter = {
        productType: iap.ProductType.AUTORENEWABLE,
        queryType: queryType,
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
  // ...
              this.queryPurchases(iap.PurchaseQueryType.UNFINISHED);
```

---
title: "Integrating Payment Services"
source: https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/develop-payment-access
fileName: develop-payment-access
lang: en
section: "Development and testing > Atomic service development > Guides > Developing an Atomic Service with ASCF > Development Guide > Open Capabilities"
updated: "2026-11-19 02:50:14"
---
# Integrating Payment Services

#### Integrating IAP Kit

IAP Kit can be easily integrated into your atomic services to deliver a convenient in-app payment experience. With the system-level payment APIs provided by IAP Kit, your atomic services can quickly show the IAP checkout screen for users to pay for various virtual products sold within it. For details, please refer to the [IAP Kit Development Guide](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/iap-kit-guide).

The table below lists the **digital products (virtual products)** that users can purchase within the atomic services.

| Product Type | Definition | Validity Period | Benefit Maintenance by Your Side | Example |
| --- | --- | --- | --- | --- |
| Consumables | Depleted as they are used and requiring another purchase. | No limit | The user benefit will not be maintained once it is delivered. | In-game currencies and items |
| Non-consumables | Purchased once and owned permanently. | Permanent | The user benefit will be permanently maintained. | Extra game levels in a game or permanent membership of an app |
| Auto-renewable subscriptions | Value-added functions or content available to users in a specified period of time after purchase. The subscriptions automatically renew on a recurring basis until users cancel the subscriptions. | Recurring cycles | The user benefit will be periodically maintained. | Time-limited memberships that are automatically renewed, for example, auto-renewal monthly video membership |
| Non-renewable subscriptions | Value-added functions or content available to users in a specified period of time after purchase. Users cannot access the functions or content after the period ends unless they make another purchase (auto-renewable subscription or non-renewable subscription). | One cycle | The user benefit will be maintained within a cycle. | Time-limited memberships, such as a one-month video membership |

```
has.createIap({
  // Replace it with the actual product ID.
  productId: 'product_id',
  productType: 0,
  developerPayload: '',
  reservedInfo: '{"key1":"value1"}',
  promotionalOfferId: '',
  applicationUserName: '',
  jwsRepresentation: '',
  success: (res) => {
    console.info('createIap success', res);
  },
  fail: (err) => {
    console.error('createIap fail', err);
  },
  complete: (res) => {
    console.info('createIap complete', res);
  }
});
```

#### Using Unified Checkout for External Payment

After a user selects a product in your atomic service and taps to place an order, ASCF provides an API to launch the unified checkout screen. The user then selects a third-party payment method to complete payment for the order.

#### Integration Process

The table below describes how to implement external payment via unified checkout.

| Step | Description |
| --- | --- |
| (Optional) Register a merchant account. | The third-party payment will be completed directly on the third-party payment platform. Therefore, you may need to register or create a merchant account on this platform. (You are advised to use a new merchant account to distinguish it from existing ones.) |
| [Enable the product and configure the payment modes](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/payment-common-pay-introduction#product-enabling-and-configuration). | Request to enable third-party payment and configure related payment modes. |
| Integrate unified checkout. | Integrate unified checkout according to the [development procedure](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/payment-common-pay-external#development-procedure) for external payment. |

The service process is described in the figure below:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1b/v3/B7uYmJ-1RQSKWI4hi_qBJg/en-us_image_0000002789195656.png?HW-CC-KV=V1&HW-CC-Date=20261205T130650Z&HW-CC-Expire=31536000000&HW-CC-Sign=ED4395F42EA62B7D7792267B6B8484E2C6E673DF5796EA634625E541CCD0E0AD)

The client calls the **cashierPicker** API to launch the unified checkout screen of Payment Kit based on the payment modes enabled by the merchant. For details about the API, please refer to the [payment API reference](https://developer.huawei.com/consumer/en/doc/atomic-references/apis-payment#hascashierpicker). After the user selects a payment method, the client calls the [requestPayment](https://developer.huawei.com/consumer/en/doc/atomic-references/apis-payment#hasrequestpayment) API to redirect the user to the third-party payment screen.

**Example**

```
has.cashierPicker({
  tradeSummary: '',
  amount: 100,
  currency: 'CNY',
  extraInfo: '',
  success: (res) => {
    console.info('cashierPicker success', res.clientToken);
    setTimeout(() => {
      has.requestPayment({
        orderStr: `{"nextAction":"L","linkUrl":"https://www.***.pay.com/h5pay?prepay_id=***&sign=***","scheme":"","clientToken":"${res.clientToken}"}`,
        payload: 'AP',
        success: (res) => {
          console.info('requestPayment success', res);
        },
        fail: (err) => {
          console.error('requestPayment fail', err);
        },
        complete: (res) => {
          console.info('requestPayment complete', res);
        }
      });
    }, 1000);
  },
  fail: (err) => {
    console.error('cashierPicker fail', err);
  },
  complete: (res) => {
    console.info('cashierPicker complete', res);
  }
});
```

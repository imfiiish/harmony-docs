---
title: "Combined Payment for Platform Merchants"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/payment-partner-combined
fileName: payment-partner-combined
lang: en
section: "Guides and API references > Guides > Application Services > Payment Kit"
updated: "2026-12-02 11:48:22"
---
# Combined Payment for Platform Merchants

#### Use Cases

Since version 4.1.0(11), the combined payment scenario is supported for platform merchants.

A user purchases a travel package on an app or atomic service of a merchant. The package includes different products such as air tickets, insurance, and hotels, which correspond to different merchants. However, the user makes only one payment. A platform merchant can integrate the combined payment function to combine orders from different merchants into one order for payment.

Supported merchant model: platform merchant

Combined payment screen of Huawei Pay:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1e/v3/bbtoZo0WRLylX7jiF6T4kw/en-us_image_0000002828550453.png?HW-CC-KV=V1&HW-CC-Date=20261205T130503Z&HW-CC-Expire=31536000000&HW-CC-Sign=B88514042650B582147BF13AD0454E9D4FC87373ECD0B466F8B78F48CD34612E)

#### Service Process

By integrating combined payment of Payment Kit, you can combine multiple sub-orders into one main order for payment. The integration process is as follows.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c3/v3/77TUuB_bRiqRR1-zUs8d-Q/en-us_image_0000002828670385.png?HW-CC-KV=V1&HW-CC-Date=20261205T130503Z&HW-CC-Expire=31536000000&HW-CC-Sign=03729561674E37D6642003DAB18C95080373A4B9C526AD8DA85F941B0A241387)

1. The merchant client requests the merchant server to create a combined order for payment.
2. The merchant server calls the [pre-ordering API for combined payment of platform merchants](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-partner-combined-app-prepay) of the Payment Kit server.
3. The Payment Kit server returns the prepayment ID (**prepayId**) to the merchant server.
4. The merchant server constructs the order information parameter [orderStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-model#orderstr) and returns it to the client.
5. The merchant client uses **orderStr** as an input parameter to call the [requestPayment](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-paymentservice#requestpayment) API to launch the checkout screen of Payment Kit.
6. The Payment Kit client displays the checkout screen, where details about multiple orders can be queried.
7. The user completes the payment operation on the checkout screen of the Payment Kit client.
8. The Payment Kit server processes the payment and asynchronously processes the payment order.
9. The Payment Kit server synchronously returns the payment result to the Payment Kit client.
10. The Payment Kit client displays the payment result screen.
11. After the user closes the payment result screen, the Payment Kit client returns the payment status to the merchant client.
12. After the Payment Kit server asynchronously processes the payment, it calls the callback API passed through **callbackUrl** during merchant pre-ordering to return the payment result to the merchant server.
13. After receiving the payment result callback response, the merchant server performs [SM2-based signature verification](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-rest-overview#signature-verification-rules) on the payment result.

#### API Description

APIs use either a promise or AsyncCallback to return the result. The APIs that use a promise provide the same functions as their counterparts that use an AsyncCallback. For details about the API, please refer to [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-paymentservice).

| API Name | Description |
| --- | --- |
| requestPayment(context:common.UIAbilityContext, orderStr: string): Promise<void>; | Launches the checkout screen of Payment Kit. |
| requestPayment(context:common.UIAbilityContext, orderStr: string, callback: AsyncCallback<void>): void; | Launches the checkout screen of Payment Kit. |

#### Development Procedure

#### Pre-ordering (Server Development)

1. Call the [pre-ordering API for combined payment of platform merchants](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-partner-combined-app-prepay) based on the merchant model to obtain the prepayment ID (**prepayId**).
  To ensure the security and reliability of payment orders, the input parameters in the request body and the **PayMercAuth** object in the request header need to be sorted and concatenated for signing. For details, please refer to [Signing Rules](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-rest-overview#signing-rules).
2. Construct the combined order information parameter [orderStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-model#orderstr) and return it to the client. For details about the sample code of a service API request, please refer to [Service API Request](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/payment-server-connect#service-api-request).

#### Launching the Huawei Pay Checkout Screen (On-Device Development)

Use [orderStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-model#orderstr) returned by the server to call the [requestPayment](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-paymentservice#requestpayment) API to launch the checkout screen of Payment Kit. The logic of launching the checkout screen for combined payment is the same as that in the basic payment scenario. For details, please refer to [Launching the Huawei Pay Checkout Screen (On-Device Development)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/payment-payment-process#launching-the-huawei-pay-checkout-screen-on-device-development).

#### Payment Result Callback Notification (Server Development)

After the payment is successful, the Huawei Pay server calls the callback API provided by you to send the payment information to your server. For details about the callback information, please refer to the [combined payment result callback notification for platform merchants](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-partner-combined-notify).

To ensure the validity of the information, the merchant server needs to perform [SM2-based signature verification](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-rest-overview#signature-verification-rules) on the returned payment information. Pay attention to the following during signature verification:

1. Use the complete content of the notification for signature verification.
2. Before signature verification, sort and combine the returned data. The **sign** field indicates the signature value. The content to be verified must exclude the **sign** field.
3. Use the [Huawei Pay certificate](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/payment-certificates-config#huawei-pay-certificate) as the public key for signature verification.

#### Extension

After implementing the preceding capabilities, you can also call the following APIs to perform other order-related operations.

#### Platform Merchant

[Query a combined payment order](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-partner-combined-merc-query-order), [apply for a refund](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-partner-combined-refund), [query a refund order](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-partner-combined-merc-query-refund), [query a reconciliation statement](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-partner-agent-query-trade-bill), and [query a settlement bill](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-partner-agent-query-settle-bill).

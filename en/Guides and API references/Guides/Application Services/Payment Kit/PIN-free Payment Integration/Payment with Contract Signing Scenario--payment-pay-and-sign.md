---
title: "Payment with Contract Signing Scenario"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/payment-pay-and-sign
fileName: payment-pay-and-sign
lang: en
section: "Guides and API references > Guides > Application Services > Payment Kit > PIN-free Payment Integration"
updated: "2026-12-02 11:48:45"
---
# Payment with Contract Signing Scenario

#### Use Cases

Since version 4.1.0(11), the payment with contract signing scenario is supported.

After a user selects different products in a merchant app or atomic service and confirms the order, the user is redirected to the confirmation screen for payment with contract signing. After the user completes the payment and signs the contract, the merchant can directly initiate entrusted payment when the user purchases products again, reducing the need for the user to perform operations such as opening the checkout screen and entering the payment password.

Supported merchant models: direct merchants, service providers, and platform merchants

The following figure shows the payment with contract signing screen of Huawei Pay.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dd/v3/Y09LS79gR7G0p9ofh-qJRg/en-us_image_0000002800270496.png?HW-CC-KV=V1&HW-CC-Date=20261205T130503Z&HW-CC-Expire=31536000000&HW-CC-Sign=4A9B8217790E0CEBE71FE865DF52B75DF3B594B4DF4E564AD18A98B6EEA51832)

#### Service Process

By integrating the payment with contract signing capability provided by Payment Kit, you can enable users to quickly establish contracted auto-debit relationships with merchants after completing the payment. The integration process is as follows.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/61/v3/blHP5plrS1eMn9RZc3C-vQ/en-us_image_0000002800110560.png?HW-CC-KV=V1&HW-CC-Date=20261205T130503Z&HW-CC-Expire=31536000000&HW-CC-Sign=D509D658379DC9E4A3406F457E6F46F84673A7902D2EBE2866379057805214C9)

1. The merchant client requests the merchant server to create a product order.
2. The merchant server calls the [pre-ordering API for direct merchants](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-pas-prepay) or [pre-ordering API for service providers](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-partner-pas-prepay) of the Payment Kit server.
3. The Payment Kit server returns the prepayment ID (**prepayId**) to the merchant server.
4. The merchant server constructs the order information parameter [orderStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-model#orderstr) and returns it to the merchant client.
5. The merchant client uses **orderStr** to call the [requestPayment](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-paymentservice#requestpayment) API to launch the checkout screen of Payment Kit.
6. The Payment Kit client displays the checkout screen.
7. The user completes the payment through the checkout screen and signs the contract.
8. The Payment Kit server processes the payment and returns the payment processing success result to the Payment Kit client.
9. Payment Kit asynchronously processes the payment and calls back the payment result to the merchant server. (No payment result callback notification is sent in the payment failure scenario.) The merchant server performs [SM2-based signature verification](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-rest-overview#signature-verification-rules) on the payment result.
10. The Payment Kit server processes the contract signing and returns the contract signing processing success result to the Payment Kit client.
11. The Payment Kit server asynchronously processes the contract signing and calls back the contract signing result to the merchant server. (No callback result notification is sent in the contract signing cancellation and failure scenarios.) The merchant server performs [SM2-based signature verification](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-rest-overview#signature-verification-rules) on the contract signing result.
12. The Payment Kit client displays the result screen.
13. After the user closes the result screen, the Payment Kit client returns the payment status to the merchant client.
14. The merchant client performs subsequent operations.

#### API Description

APIs use either a promise or AsyncCallback to return the result. The APIs that use a promise provide the same functions as their counterparts that use an AsyncCallback. For details about the API, please refer to [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-paymentservice).

| API Name | Description |
| --- | --- |
| requestPayment(context:common.UIAbilityContext, orderStr: string): Promise<void>; | Launches the checkout screen of Payment Kit. |
| requestPayment(context:common.UIAbilityContext, orderStr: string, callback: AsyncCallback<void>): void; | Launches the checkout screen of Payment Kit. |

#### Development Procedure

#### Pre-ordering (Server Development)

1. Call the [pre-ordering API for direct merchants](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-pas-prepay) or [pre-ordering API for service providers](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-partner-pas-prepay) based on the merchant model to obtain the prepayment ID (**prepayId**).
  To ensure the security and reliability of payment orders, the input parameters in the request body and the **PayMercAuth** object in the request header need to be sorted and concatenated for signing. For details, please refer to [Signing Rules](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-rest-overview#signing-rules).
2. Construct the order information parameter [orderStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-model#orderstr) and return it to the client. For details about the sample code of the service API request, please refer to [Service API Request](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/payment-server-connect#service-api-request).

#### Launching the Huawei Pay Checkout Screen (On-Device Development)

Use [orderStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-model#orderstr) to call the [requestPayment](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-paymentservice#requestpayment) API to launch the checkout screen of Payment Kit.

The logic of launching the checkout screen for payment with contract signing is the same as that in the basic payment scenario. For details, please refer to [Launching the Huawei Pay Checkout Screen (On-Device Development)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/payment-payment-process#launching-the-huawei-pay-checkout-screen-on-device-development).

#### Processing the Payment with Contract Signing Result (Server Development)

When constructing the parameter of the [pre-ordering request for direct merchants](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-pas-prepay) or [pre-ordering request for service providers](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-partner-pas-prepay), the merchant passes a **callbackUrl**. After the payment and contract signing are complete, the Huawei Pay server calls the **callbackUrl** in POST mode to return the payment with contract signing result to the merchant server.

- If a user has not signed in, the system will automatically launch the HUAWEI ID sign-in screen, asking the user to sign in first. If the user cancels the sign-in or the sign-in fails, the contract signing process will be interrupted.
- A successful request to the payment with contract signing API does not necessarily mean that the payment or contract signing is successful. You are advised not to use the result returned by the contract signing screen of the client as the final payment and contract signing result of the user. Instead, use the result notification received by the server or the result returned by the query API.

To ensure the validity of the information, the merchant server needs to perform [SM2-based signature verification](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-rest-overview#signature-verification-rules) on the returned payment information. Pay attention to the following during signature verification:

1. Use the complete content of the notification for signature verification.
2. Before signature verification, sort and combine the returned data. The **sign** field indicates the signature value. The content to be verified must exclude the **sign** field.
3. Use the [Huawei Pay certificate](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/payment-certificates-config#huawei-pay-certificate) as the public key for signature verification.

#### Extension

After implementing the payment with contract signing capability, you can also call the following APIs to perform order-related operations.

#### Direct Merchant

[Query a payment order](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-pas-merc-query-order), [apply for refund](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-pas--refund), [query a refund order](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-pas-merc-query-refund), [query a contract signing order](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-withhold-query-contractcode), [apply for contract termination](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-pas-withhold-unsign), [query a reconciliation statement](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-query-trade-bill), and [query a settlement bill](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-query-settle-bill).

#### Service Provider

[Query a payment order](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-partner-pas-merc-query-order), [apply for refund](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-partner-pas-refund), [query a refund order](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-partner-pas-merc-query-refund), [query a contract signing order](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-partner-withhold-query-contractcode), [apply for contract termination](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-partner-pas-unsign), [query a reconciliation statement](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-partner-agent-query-trade-bill), and [query a settlement bill](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-partner-agent-query-settle-bill).

---
title: "(Optional) Configuration in Specific Scenarios"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/payment-product-configuration
fileName: payment-product-configuration
lang: en
section: "Guides and API references > Guides > Application Services > Payment Kit > Preparations"
updated: "2026-12-02 11:48:45"
---
# (Optional) Configuration in Specific Scenarios

If any of the following scenarios is involved, you need to enable or configure related products in advance. If none of the following scenarios is involved, go to the [next section](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/payment-config-agc).

#### Scenario 1: Enabling a Product

In some payment scenarios, product enabling is required. If a non-enabled product is directly accessed, the merchant may receive an error message indicating that the product example is not found or the operation is not supported when requesting an open API of Huawei Pay. To enable a product, the merchant needs to communicate with Huawei Pay (click [here](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/payment-service-support) for cooperation consultation) and then apply for enabling the product.

The payment scenarios involving product enabling are as follows:

- [Combined payment for platform merchants](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/payment-partner-combined)
- [Payment with contract signing](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/payment-pay-and-sign)
- [Contracted auto-debit](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/payment-withhold-process)
- [Unified checkout payment](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/payment-common-pay-introduction)

Involved merchants: direct merchants, service providers, and platform merchants

Handler: merchant product personnel, merchant BDs, and others

#### Scenario 2: Downloading a Settlement Bill

To generate and download a bill, the administrator set by the merchant during registration on the [Huawei Pay merchant platform](https://petalpay-merchant.cloud.huawei.com/) needs to enable the function of obtaining the bill on the function settings page under product functions in the merchant center on the [Huawei Pay merchant platform](https://petalpay-merchant.cloud.huawei.com/). After the function is enabled, bills for the previous day will be generated on the next day.

Involved merchants: direct merchants, service providers, and platform merchants

Handler: super administrator set by the merchant on the [Huawei Pay merchant platform](https://petalpay-merchant.cloud.huawei.com/).

#### Scenario 3: Initiating a Refund by a Service Provider on Behalf of a Special Merchant

In the service provider merchant model, if a special merchant needs to initiate a refund, the service provider needs to initiate the refund on behalf of the special merchant. In this case, the service provider needs to apply for API refund authorization on the Huawei Pay merchant platform to complete the authorization operation for the special merchant.

Involved merchant: service provider

Handler: super administrator set by the merchant on the [Huawei Pay merchant platform](https://petalpay-merchant.cloud.huawei.com/).

#### Scenario 4: Setting the Balance Threshold for a Payment Account

Transaction funds of merchants will be settled to their card. A merchant can set the balance threshold for the payment account, and top up and retain a certain balance in the payment account to ensure that the refund function is available.

Involved merchants: direct merchants, service providers, and platform merchants

Handler: super administrator set by the merchant on the [Huawei Pay merchant platform](https://petalpay-merchant.cloud.huawei.com/).

#### Scenario 5: Bill Allocation

If a merchant needs to allocate a bill, the merchant can use the **allocationType** field in the [pre-ordering API for direct merchants](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-prepay) or [pre-ordering API for platform merchants/service providers](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-agent-prepay). Before using this field, the merchant needs to communicate with Huawei Pay (click [here](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/payment-service-support) for cooperation consultation), applies for enabling the bill allocation capability, and configures the capability.

Involved merchants: direct merchants, service providers, and platform merchants

Handler: super administrator set by the merchant on the [Huawei Pay merchant platform](https://petalpay-merchant.cloud.huawei.com/).

---
title: "(Optional) Preparing for e-CNY Payment Integration"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/payment-digital-cny-pay-preparations
fileName: payment-digital-cny-pay-preparations
lang: en
section: "Guides and API references > Guides > Application Services > Payment Kit > Preparations"
updated: "2026-12-02 11:49:19"
---
# (Optional) Preparing for e-CNY Payment Integration

Skip this step if the e-CNY payment capability does not need to be integrated, or the merchant has been registered through an operating organization or handling service organization and the merchant ID and app ID have been obtained.

e-CNY payment is only available to merchants who have been registered through an operating organization or handling service organization. Before development, ensure that the merchant has been registered. (You can dial the e-CNY customer service hotline 956196 and follow the instructions to complete the registration.)

After a merchant is registered, the e-CNY operating organization will allocate a merchant ID and app ID. The merchant ID and app ID are mandatory input parameters for calling [open APIs](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-ecnypaymentservice).

#### Configuring the App

Add the wallet **schemes** configuration to the **entry/src/main/module.json5** file of the built app or atomic service. The following is an example:

```
{
  "module": {
    "querySchemes": [
      "wallet"
    ]
  }
}
```

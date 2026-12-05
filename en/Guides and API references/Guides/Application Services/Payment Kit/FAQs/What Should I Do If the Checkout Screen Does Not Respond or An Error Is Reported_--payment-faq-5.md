---
title: "What Should I Do If the Checkout Screen Does Not Respond or An Error Is Reported?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/payment-faq-5
fileName: payment-faq-5
lang: en
section: "Guides and API references > Guides > Application Services > Payment Kit > FAQs"
updated: "2026-12-02 11:49:10"
---
# What Should I Do If the Checkout Screen Does Not Respond or An Error Is Reported?

Generally, this error occurs because the input parameter format is incorrect. Locate the error based on the payment callback information. Pay attention to the following points:

- Check the format of the [orderStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-model#orderstr) input parameter. The parameter must be in the **JsonStr** format (refer to the [sample code](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/payment-payment-process#launching-the-huawei-pay-checkout-screen-on-device-development)), and cannot be a JSON object or repeatedly serialized.
- Ensure that the value of the **noncestr** parameter in each payment request is unique.
- Check whether the timestamp format is incorrect.
- Check whether the parameters have been sorted and concatenated before signing.
- Reassign values to the signed input parameters.
- Check whether the order corresponding to **prepay_id** has expired or been paid.

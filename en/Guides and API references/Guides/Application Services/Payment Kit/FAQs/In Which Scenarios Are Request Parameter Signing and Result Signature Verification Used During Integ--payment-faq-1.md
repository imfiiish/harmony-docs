---
title: "In Which Scenarios Are Request Parameter Signing and Result Signature Verification Used During Integration Development?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/payment-faq-1
fileName: payment-faq-1
lang: en
section: "Guides and API references > Guides > Application Services > Payment Kit > FAQs"
updated: "2026-12-02 11:48:34"
---
# In Which Scenarios Are Request Parameter Signing and Result Signature Verification Used During Integration Development?

1. Signing: The merchant server must sign a request for a Payment Kit open API before sending the request.
2. Signature verification: The merchant server needs to use the public key of Huawei Pay to verify the signature of the response received from the Payment Kit server or the received callback notification request. For details, please refer to [Signing Rules](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-rest-overview#signing-rules) and [Signature Verification Rules](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-rest-overview#signature-verification-rules).

---
title: "Will the Signature Be Verified for API Request If the bodySign Field in the Request Header PayMercAuth Is Empty? Or, Will the Field Be Verified First?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/payment-faq-21
fileName: payment-faq-21
lang: en
section: "Guides and API references > Guides > Application Services > Payment Kit > FAQs"
updated: "2026-12-02 11:49:22"
---
# Will the Signature Be Verified for API Request If the bodySign Field in the Request Header PayMercAuth Is Empty? Or, Will the Field Be Verified First?

Related fields in the request header **PayMercAuth** will be verified before signature verification. If the **bodySign** field is empty, the Payment Kit server will not verify the signature and will directly send an exception response to the merchant.

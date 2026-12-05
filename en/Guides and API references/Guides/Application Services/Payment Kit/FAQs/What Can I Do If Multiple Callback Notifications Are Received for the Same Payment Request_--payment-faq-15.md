---
title: "What Can I Do If Multiple Callback Notifications Are Received for the Same Payment Request?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/payment-faq-15
fileName: payment-faq-15
lang: en
section: "Guides and API references > Guides > Application Services > Payment Kit > FAQs"
updated: "2026-12-02 11:49:21"
---
# What Can I Do If Multiple Callback Notifications Are Received for the Same Payment Request?

- If the returned response format does not meet the requirements (for example, the response format is not **application/json** or the response packet is not **{"resultCode":"000000","resultDesc":"Success."}**), handle it by referring to [Notification Callback API Description](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-rest-overview#notification-callback-api-description).
- Check whether the self-verification callback API can receive responses properly. For example, if the connection to the Payment Kit server times out, a retry callback will also be triggered.

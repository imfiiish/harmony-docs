---
title: "What Are subGroupId (Subscription Group ID), subGroupGenerationId (Subscription Group Generation ID), and subscriptionId (Subscription ID)?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/iap-faq-20
fileName: iap-faq-20
lang: en
section: "Guides and API references > Guides > Application Services > IAP Kit > FAQs"
updated: "2026-12-02 11:49:22"
---
# What Are subGroupId (Subscription Group ID), subGroupGenerationId (Subscription Group Generation ID), and subscriptionId (Subscription ID)?

- **subGroupId** identifies a subscription group, which contains multiple auto-renewable subscriptions.
- **subGroupGenerationId** is a unique ID that identifies a user's consecutive subscriptions within the same subscription group. This ID is generated when a user subscribes to a product for the first time. The ID remains unchanged when the user subscribes to other products in the same subscription group. The ID changes when the user subscribes to a product again after the subscription expires and the [account hold period](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/iap-subscription-functions#account-hold-period) ends.
- **subscriptionId** identifies the subscription relationship between a user and a product in a subscription group.

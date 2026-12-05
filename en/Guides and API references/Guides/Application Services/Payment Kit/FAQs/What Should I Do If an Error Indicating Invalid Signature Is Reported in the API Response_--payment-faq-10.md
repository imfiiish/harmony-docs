---
title: "What Should I Do If an Error Indicating Invalid Signature Is Reported in the API Response?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/payment-faq-10
fileName: payment-faq-10
lang: en
section: "Guides and API references > Guides > Application Services > Payment Kit > FAQs"
updated: "2026-12-02 11:49:20"
---
# What Should I Do If an Error Indicating Invalid Signature Is Reported in the API Response?

1. Verify that the private key used for signing pairs the public key uploaded to the merchant platform.
2. Verify that the character strings to be signed are correctly concatenated. The fields to be signed in an object need to be sorted before concatenation. The nested lower-level objects in an object also need to be sorted before concatenation. For details, please refer to [Signing Rules](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-rest-overview#signing-rules).
3. Verify that the naming convention of the sorted and concatenated fields is consistent with that of the request parameters. For example, if the signed fields use the Hungarian notation, the request parameters should use the camelCase notation. Otherwise, the signed content will be inconsistent with the verified content.
4. Verify that signing content field (for example, **sign**) is correctly set. For example, if the signed content is not promptly set to the **sign** field, the fixed **sign** content is always used to initiate the request.
5. Verify that the signing algorithm is consistent with the required one.

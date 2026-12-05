---
title: "Is the mobile number authorization permanent? When should user authorization be re-applied?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-common-account-13
fileName: faqs-common-account-13
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > FAQs > Product > Account FAQs"
updated: "2025-11-18 08:00:04"
---
# Is the mobile number authorization permanent? When should user authorization be re-applied?

Only one-time authorization is supported. This means that user authorization is required each time the mobile number needs to be obtained. The mobile number obtained can be used to establish a mapping between the HUAWEI ID (OpenID and UnionID), mobile number, and user account. When the user opens the atomic service again, the OpenID and UnionID can be retrieved through the silent login with the HUAWEI ID. Based on this mapping, the user account can be identified for ongoing services without the need for obtaining the mobile number again.

You can determine whether to request the mobile number from users again based on service requirements. If the mobile number remains valid and no risk control is triggered, there is no need to trigger mobile number authorization again. If the mobile number needs to be re-verified due to exceptions (for example, verification expiry or change in user account or HUAWEI ID), instruct the user to tap the button to trigger the mobile number authorization again.

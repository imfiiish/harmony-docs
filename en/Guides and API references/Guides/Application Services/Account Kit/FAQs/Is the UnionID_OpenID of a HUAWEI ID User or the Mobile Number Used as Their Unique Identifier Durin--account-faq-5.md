---
title: "Is the UnionID/OpenID of a HUAWEI ID User or the Mobile Number Used as Their Unique Identifier During One-Tap Sign-In with a HUAWEI ID?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-faq-5
fileName: account-faq-5
lang: en
section: "Guides and API references > Guides > Application Services > Account Kit > FAQs"
updated: "2026-12-02 11:49:14"
---
# Is the UnionID/OpenID of a HUAWEI ID User or the Mobile Number Used as Their Unique Identifier During One-Tap Sign-In with a HUAWEI ID?

It is recommended that the UnionID or OpenID of a HUAWEI ID user be used as their unique identifier, and the user's account in the app be associated with the mobile number bound to the HUAWEI ID. The UnionID and OpenID do not change. Even if the mobile number bound to a HUAWEI ID is changed, the user can still use the HUAWEI ID to sign in to the original bound account within the app. This approach ensures seamless connectivity of user accounts across diverse devices, scenarios, and services (such as apps and atomic services), thereby guaranteeing a consistent user experience. If the mobile number of a HUAWEI ID is used as the unique identifier of a user, once a new mobile number is bound to the HUAWEI ID, subsequent sign-ins will use the account linked to the new mobile number. Check [Scenario Design](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-phone-unionid-login#scenario-design) for the detailed process of one-tap sign-in with HUAWEI ID.

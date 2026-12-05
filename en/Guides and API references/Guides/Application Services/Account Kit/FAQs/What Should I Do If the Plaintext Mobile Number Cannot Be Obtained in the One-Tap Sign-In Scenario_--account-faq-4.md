---
title: "What Should I Do If the Plaintext Mobile Number Cannot Be Obtained in the One-Tap Sign-In Scenario?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-faq-4
fileName: account-faq-4
lang: en
section: "Guides and API references > Guides > Application Services > Account Kit > FAQs"
updated: "2026-12-02 11:48:57"
---
# What Should I Do If the Plaintext Mobile Number Cannot Be Obtained in the One-Tap Sign-In Scenario?

Before reading this section, ensure that the anonymous mobile number can be successfully obtained in the HUAWEI ID one-tap sign-in scenario. Perform the following steps if the plaintext anonymous mobile number cannot be obtained in the one-tap sign-in scenario:

1. Check whether a mobile number is bound to the HUAWEI ID. If not, show the sign-in screen that contains other sign-in options.
2. The HUAWEI ID used for one-tap sign-in must be from the Chinese mainland.
3. Ensure that **authCode** used by your app to obtain the mobile phone from the server is obtained through the one-tap HUAWEI ID sign-in component. For details, please refer to [App-Side Development](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-phone-unionid-login#app-side-development).

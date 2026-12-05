---
title: "Management Rules for Using the Sign-in Capability of Account Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/account-guide-atomic-detailedrules
fileName: account-guide-atomic-detailedrules
lang: en
section: "Development and testing > Atomic service development > Guides > Developing an Atomic Service with ArkTS > Atomic Service Development > Operations Fulfillment Capability Development > Account"
updated: "2026-11-19 02:50:19"
---
# Management Rules for Using the Sign-in Capability of Account Kit

To ensure a seamless sign-in experience, Huawei has formulated the management rules for using the sign-in capability of Account Kit in accordance with the [HUAWEI Developers Service Agreement](https://developer.huawei.com/consumer/en/doc/start/agreement-0000001052728169), [Agreement on Use of Huawei APIs](https://developer.huawei.com/consumer/en/doc/app/20209), [Atomic Service Review Guidelines](https://developer.huawei.com/consumer/en/doc/app/50129), and other relevant agreements and applicable laws and regulations. These guidelines are applicable to all atomic services that use HUAWEI ID sign-in. Below are the requirements that should be adhered to.

#### Review Requirements for Atomic Service Release

The sign-in capability provided by Account Kit enables atomic services to quickly obtain user identifiers and establish an account system. HarmonyOS atomic services to be released to HUAWEI AppGallery must comply with the following requirements:

(1) If you need to build an account system for your atomic service, it is a must to use the [silent sign-in](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/account-atomic-silent-login#use-cases) capability.

(2) If you want to synchronize historical data assets for a user when linking the user with a registered account, you can apply for [obtaining the mobile number](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/account-guide-atomic-get-phonenumber) from the user.

(3) You can design the sign-in page or sign-in panel to implement quick sign-in. For more account specifications, see [Best Design Practices > Account](https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/accounts-0000001967444380).

#### Addendum

This document is subject to periodic updates to reflect changes in applicable laws and regulations, as well as advancements in industry practices. We encourage you to regularly review this document to ensure you have access to the latest information.

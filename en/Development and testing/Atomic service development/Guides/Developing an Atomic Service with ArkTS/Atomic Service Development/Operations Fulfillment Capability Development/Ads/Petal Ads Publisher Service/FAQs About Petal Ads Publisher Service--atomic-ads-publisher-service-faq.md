---
title: "FAQs About Petal Ads Publisher Service"
source: https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/atomic-ads-publisher-service-faq
fileName: atomic-ads-publisher-service-faq
lang: en
section: "Development and testing > Atomic service development > Guides > Developing an Atomic Service with ArkTS > Atomic Service Development > Operations Fulfillment Capability Development > Ads > Petal Ads Publisher Service"
updated: "2026-11-19 02:50:31"
---
# FAQs About Petal Ads Publisher Service

#### Why Is a White Screen Displayed When an Ad Is Displayed?

If a white screen is displayed during ad display, the possible cause is that the ad style does not match the UI format. Banner ads should be displayed using [AutoAdComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-autoadcomponent); native ads and roll ads should be displayed using [AdComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-adcomponent); rewarded ads and interstitial ads should be displayed using [showAd](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-advertising#advertisingshowad).

Recommended troubleshooting procedure:

1. Obtain and record the ad data returned when the ad is requested.
2. Compare the input ad data used for display with the data returned by the ad request to ensure consistency.
3. Check whether the requested ad format matches the display component being used.

#### What Are the Restrictions on Petal Publisher Center?

Due to factors such as foreign exchange regulations and tax considerations in your country/region, Petal Ads Publisher Service is not yet available to individual developers in your location. You are required to complete identity verification to become an enterprise developer on HUAWEI Developers. This rule also applies to enterprises that have obtained authorization from app developers.

---
title: "Why Is a White Screen Displayed When an Ad Is Displayed?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/ads-publisher-service-faq-4
fileName: ads-publisher-service-faq-4
lang: en
section: "Guides and API references > Guides > Application Services > Ads Kit > Petal Ads Publisher Service > FAQs About Petal Ads Publisher Service"
updated: "2026-12-02 11:49:23"
---
# Why Is a White Screen Displayed When an Ad Is Displayed?

If a white screen is displayed during ad display, the possible cause is that the ad style does not match the UI format. Banner ads should be displayed using [AutoAdComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-autoadcomponent); native ads, splash ads, and roll ads should be displayed using [AdComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-adcomponent); rewarded ads and interstitial ads should be displayed using [showAd](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-advertising#advertisingshowad).

Recommended troubleshooting procedure:

1. Obtain and record the ad data returned when the ad is requested.
2. Compare the input ad data used for display with the data returned by the ad request to ensure consistency.
3. Check whether the requested ad format matches the display component being used.

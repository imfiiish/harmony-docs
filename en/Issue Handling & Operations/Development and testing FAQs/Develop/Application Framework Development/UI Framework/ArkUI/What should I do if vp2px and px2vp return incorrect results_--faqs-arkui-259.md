---
title: "What should I do if vp2px and px2vp return incorrect results?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-259
fileName: faqs-arkui-259
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:47:07"
---
# What should I do if vp2px and px2vp return incorrect results?

1. vp2px and px2vp are global APIs of ArkUI. These APIs have been marked as deprecated and are not recommended. During application startup or when they are called by non-UI threads, the UI instance is unclear, and the virtual pixel ratio of the default screen is used for conversion. As a result, the conversion result is not as expected.
2. vp2px and px2vp of UIContext are recommended as the alternative APIs. They ensure that the UI instance is created before being called and return correct results.

**Reference**

[Pixel Units](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-pixel-units)

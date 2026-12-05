---
title: "What is the difference between pushPathByName and pushDestinationByName in Navigation?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-264
fileName: faqs-arkui-264
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:47:07"
---
# What is the difference between pushPathByName and pushDestinationByName in Navigation?

[pushDestinationByName](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation#pushdestinationbyname11) has the context object bound and verifies the context consistency when called, while [pushPathByName](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation#pushpathbyname10) does not perform this verification.

Different windows run different UIContexts. In the single-window scenario, only the return values are different. In the cross-window scenario, you need to pay attention to the matching of UIContext.

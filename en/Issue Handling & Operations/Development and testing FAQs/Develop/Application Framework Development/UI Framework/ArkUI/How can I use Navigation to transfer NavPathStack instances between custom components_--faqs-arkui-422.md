---
title: "How can I use Navigation to transfer NavPathStack instances between custom components?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-422
fileName: faqs-arkui-422
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:47:09"
---
# How can I use Navigation to transfer NavPathStack instances between custom components?

- Method 1: Use the @Provide and @Consume decorators to transfer the NavPathStack instance to the subpage.
- Method 2: Use the OnReady callback.
- Method 3: Call the global AppStorage API.
- Method 4: Call the custom component query API. For details, see queryNavigationInfo.

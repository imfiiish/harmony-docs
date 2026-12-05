---
title: "What is the difference between setting attributes externally and setting them inside the build method for a custom component?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-232
fileName: faqs-arkui-232
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:47:06"
---
# What is the difference between setting attributes externally and setting them inside the build method for a custom component?

When a custom component is created, it is wrapped in an invisible container by default. When a custom component is declared, the attributes and styles set externally are applied to this invisible container, not to the internal root component itself.

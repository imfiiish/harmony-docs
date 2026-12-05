---
title: "How do I convert resources to the string format?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-localization-7
fileName: faqs-localization-7
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > Accessibility and Localization > Localization"
updated: "2026-05-15 01:46:48"
---
# How do I convert resources to the string format?

Resources are in the string format. You can either use **this.context.resourceManager.getStringSync($r('app.string.test').id)** for synchronous conversion into strings or use **$r('app.string.test', 2)** for formatting.

**Reference**

[getStringSync](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-resource-manager#getstringsync10)

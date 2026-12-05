---
title: "Why can the content in the RichText component be scrolled?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-112
fileName: faqs-arkui-112
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:47:04"
---
# Why can the content in the RichText component be scrolled?

The **RichText** component is implemented using **WebView** at its core. Therefore, it follows the same behavior principles as a browser. If the content inside the **RichText** component exceeds the visible area, it will trigger scrolling behavior, just as it would in a browser.

**Reference**

[RichText](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-richtext)

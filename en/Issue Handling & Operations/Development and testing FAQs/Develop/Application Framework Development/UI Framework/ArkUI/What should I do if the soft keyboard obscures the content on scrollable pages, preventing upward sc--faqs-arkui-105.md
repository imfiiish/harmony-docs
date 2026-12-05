---
title: "What should I do if the soft keyboard obscures the content on scrollable pages, preventing upward scrolling?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-105
fileName: faqs-arkui-105
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:47:03"
---
# What should I do if the soft keyboard obscures the content on scrollable pages, preventing upward scrolling?

Calculate the height of the soft keyboard, and then set the bottom margin to the height of the soft keyboard. When the soft keyboard disappears, set the bottom margin to 0. The height of the soft keyboard can be obtained by listening for the display event of the soft keyboard.

**Reference**

[@ohos.inputMethod (Input Method Framework)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inputmethod)

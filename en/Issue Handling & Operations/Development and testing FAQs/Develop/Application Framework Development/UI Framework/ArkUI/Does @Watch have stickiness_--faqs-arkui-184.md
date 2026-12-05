---
title: "Does @Watch have stickiness?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-184
fileName: faqs-arkui-184
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:47:05"
---
# Does @Watch have stickiness?

No. The callback function bound by @Watch is triggered only when the value of the state variable changes. The callback is not triggered during initialization.

**Reference**

[@Watch Decorator: Getting Notified of State Variable Changes](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-watch)

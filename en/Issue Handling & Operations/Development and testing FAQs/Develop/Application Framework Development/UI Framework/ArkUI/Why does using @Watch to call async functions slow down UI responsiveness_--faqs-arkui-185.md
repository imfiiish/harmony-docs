---
title: "Why does using @Watch to call async functions slow down UI responsiveness?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-185
fileName: faqs-arkui-185
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:47:05"
---
# Why does using @Watch to call async functions slow down UI responsiveness?

@Watch is designed for quick calculations and is executed before UI re-rendering. Avoid using **async** or **await** within @Watch as it can delay re-rendering and lead to performance issues.

**Reference**

[@Watch Decorator: Getting Notified of State Variable Changes](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-watch)

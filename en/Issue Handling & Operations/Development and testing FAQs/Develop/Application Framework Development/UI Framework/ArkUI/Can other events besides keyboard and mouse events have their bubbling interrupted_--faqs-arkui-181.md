---
title: "Can other events besides keyboard and mouse events have their bubbling interrupted?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-181
fileName: faqs-arkui-181
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:47:05"
---
# Can other events besides keyboard and mouse events have their bubbling interrupted?

It depends. If the event object has a **stopPropagation** method, you can call **event.stopPropagation()** to prevent the event from bubbling.

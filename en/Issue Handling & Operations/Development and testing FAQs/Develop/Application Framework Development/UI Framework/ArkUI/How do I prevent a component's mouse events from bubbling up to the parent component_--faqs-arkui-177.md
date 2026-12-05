---
title: "How do I prevent a component's mouse events from bubbling up to the parent component?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-177
fileName: faqs-arkui-177
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:47:05"
---
# How do I prevent a component's mouse events from bubbling up to the parent component?

To prevent mouse events from bubbling up to the parent component, simply call **stopPropagation** in the **onMouse** callback of the component.

**Reference**

[Mouse Event](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-mouse-key)

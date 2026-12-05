---
title: "How do I fix incorrect recognition of the pan gesture where container nesting is involved? (API version 9)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-172
fileName: faqs-arkui-172
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:47:05"
---
# How do I fix incorrect recognition of the pan gesture where container nesting is involved? (API version 9)

Recognition of the pan gesture requires a minimum 5 vp movement distance of a finger on the screen. You can set the **distance** parameter in **PanGesture** to **1** so that the pan gesture can be more easily recognized.

**Reference**

[PanGesture](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-gestures-pangesture)

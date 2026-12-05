---
title: "Why do custom dialog boxes fail to enter the onPageShow method?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-59
fileName: faqs-arkui-59
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:47:01"
---
# Why do custom dialog boxes fail to enter the onPageShow method?

Custom dialog boxes, as a type of custom component, have their own lifecycle callbacks: **aboutToAppear** and **aboutToDisappear**.

**onPageShow** and **onPageHide** are lifecycle callbacks for pages – custom components decorated with @Entry, and do not apply to custom dialog boxes.

**Reference**

[Custom Component Lifecycle](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-page-custom-components-lifecycle)

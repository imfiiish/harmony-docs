---
title: "How do I listen to the end time of the system animation after page switching in the Navigation component?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-410
fileName: faqs-arkui-410
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-11-20 03:44:06"
---
# How do I listen to the end time of the system animation after page switching in the Navigation component?

**Symptom**

It is required to perform operations when the pop animation of **Navigation** ends. Is there an animation end time in the **Navigation** component?

**Solution**

When pop operation is performed in **Navigation**, the **onDisappear** lifecycle of the exit page is executed after the animation ends. You can perform logic processing in **onDisappear()**.

**Reference**

[Page Lifecycle](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-navigation-navdestination#page-lifecycle)

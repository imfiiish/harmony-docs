---
title: "How do I hide the navigation bar in the Navigation component?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-149
fileName: faqs-arkui-149
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:47:05"
---
# How do I hide the navigation bar in the Navigation component?

**Symptom**

The **Navigation** component is set to be hidden, but a blank navigation bar still appears, and the navigation bar reappears after the user switches to a new page.

**Solution**

You must set the **hideTitleBar** attribute of both the **Navigation** component and its **NavDestination** child component to **true** to completely hide the navigation bar.

**Reference**

[Navigation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation#navigation10)

---
title: "How do I check whether the lower-layer page of the Navigation page is covered by Dialog?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-402
fileName: faqs-arkui-402
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-11-20 03:44:06"
---
# How do I check whether the lower-layer page of the Navigation page is covered by Dialog?

You can listen for the lifecycle of the [NavDestination](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navdestination) component through [Class (UIObserver)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uiobserver). For details about the lifecycle, see the following document. Since API version 17, the **onActive** and **onInactive** lifecycles are added. The **onInactive** and **onActive** lifecycles of the lower-layer page are triggered when dialog is displayed or destructed, respectively.

**Reference**

[Page Lifecycle](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-navigation-navdestination#page-lifecycle)

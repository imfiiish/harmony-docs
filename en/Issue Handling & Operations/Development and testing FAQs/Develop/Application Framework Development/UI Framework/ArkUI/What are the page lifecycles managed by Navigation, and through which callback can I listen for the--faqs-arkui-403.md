---
title: "What are the page lifecycles managed by Navigation, and through which callback can I listen for the page lifecycles?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-403
fileName: faqs-arkui-403
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-11-20 03:44:06"
---
# What are the page lifecycles managed by Navigation, and through which callback can I listen for the page lifecycles?

**Navigation**, as a router container, hosts its lifecycle within the [NavDestination](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navdestination) component and exposes lifecycle events as component events. **Navigation** manages the page lifecycle, including **onAppear** (a universal lifecycle event), **onShown** (executed after the **NavDestination** component layout is displayed), and **onActive** (triggered when the **NavDestination** component becomes active). For details, please refer to the following document. You can listen for the lifecycle of the **NavDestination** component through [Class (UIObserver)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uiobserver).

**Reference**

[Component Navigation (Navigation) (Recommended)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-navigation-navigation)

[Page Lifecycle](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-navigation-navdestination#page-lifecycle)

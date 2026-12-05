---
title: "By which lifecycle method can the lower-level page in the Navigation Router perceive the pop-up and destruction of the upper-level NavDestinationMode.DIALOG?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-407
fileName: faqs-arkui-407
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:47:09"
---
# By which lifecycle method can the lower-level page in the Navigation Router perceive the pop-up and destruction of the upper-level NavDestinationMode.DIALOG?

You can use **observer** to manage the lifecycle of **navDestination** in a unified manner. For details, see [on('navDestinationUpdate')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uiobserver#onnavdestinationupdate11).

Since API version 17, the [onActive](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navdestination#onactive17) and [onInactive](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navdestination#oninactive17) lifecycles are added. The **onActive** and **onInactive** lifecycles of the lower-layer page are triggered when dialog is destructed or displayed, respectively.

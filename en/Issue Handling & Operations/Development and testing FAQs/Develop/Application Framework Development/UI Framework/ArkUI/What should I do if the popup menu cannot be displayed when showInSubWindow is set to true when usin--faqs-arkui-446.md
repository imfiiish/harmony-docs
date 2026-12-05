---
title: "What should I do if the popup menu cannot be displayed when showInSubWindow is set to true when using bindPopup on a PC?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-446
fileName: faqs-arkui-446
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:47:10"
---
# What should I do if the popup menu cannot be displayed when showInSubWindow is set to true when using bindPopup on a PC?

**Question**

How can I solve the problem that when the **bindPopup** component is used on the PC and the **showInSubWindow** attribute is set to true, if the component in the popup is bound to the subwindow again, the inner popup cannot be displayed?

**Solution**

On a PC, the menu displayed by using the [bindMenu](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-menu#bindmenu) method is displayed as a subwindow by default. Subwindow popups cannot nest and bind to other subwindow popups due to system restrictions. Therefore, it is not supported to display the subwindow menu in a subwindow popup. To display **bindMenu**, set [showInSubWindow](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-menu#menuoptions10) of **bindMenu** to **false**.

**Reference**

[bindPopup](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-popup#bindpopup)

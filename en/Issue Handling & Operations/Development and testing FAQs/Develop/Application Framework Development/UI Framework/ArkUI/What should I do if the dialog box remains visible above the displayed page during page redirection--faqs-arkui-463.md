---
title: "What should I do if the dialog box remains visible above the displayed page during page redirection through customDialog?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-463
fileName: faqs-arkui-463
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-11-20 03:44:06"
---
# What should I do if the dialog box remains visible above the displayed page during page redirection through customDialog?

**Solution**

By default, the ArkUI dialog box is not a page-level dialog box. Dialog boxes do not close automatically when you switch pages unless you manually call the **close** method. To enable a dialog box to be dismissed during page redirection, consider using the navigation page displayed in dialog mode (applicable to scenarios where the navigation stack relationship needs to be maintained) or page-level dialog box (applicable to scenarios where full-screen modal coverage is required).

**Reference**

[Page Display Mode](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-navigation-navdestination#page-display-mode)

[Page-Level Dialog Box](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-embedded-dialog)

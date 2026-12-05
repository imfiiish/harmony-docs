---
title: "What is the function of the gridCount parameter in the custom dialog box (CustomDialog)?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-84
fileName: faqs-arkui-84
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:47:02"
---
# What is the function of the gridCount parameter in the custom dialog box (CustomDialog)?

The **gridCount** parameter indicates the number of grid columns occupied by the dialog box. The system divides the window width into equal regions. The number of equal regions is the number of grid columns, which varies by device. For example, if the screen density of a phone is between 320 vp and 600 vp, the number of grid columns is 4, and the valid value of **gridCount** is in the 1–4 range.

**Reference**

[CustomDialogControllerOptions (including gridCount and other parameters)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-methods-custom-dialog-box#customdialogcontrolleroptions)

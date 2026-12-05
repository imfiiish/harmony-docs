---
title: "Can soft keyboard avoidance be implemented in modal transition and sheet transition?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-453
fileName: faqs-arkui-453
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:47:10"
---
# Can soft keyboard avoidance be implemented in modal transition and sheet transition?

Modal transition does not support soft keyboard avoidance. Sheet transition can implement soft keyboard avoidance by setting the **keyboardAvoidMode** attribute. Modal transition occupies the entire screen space, and the system does not process soft keyboard avoidance by default. Sheet transition can dynamically adjust the layout position by setting the **keyboardAvoidMode** attribute. For details, please refer to [enumerated values of SheetKeyboardAvoidMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-sheet-transition#sheetkeyboardavoidmode13).

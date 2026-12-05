---
title: "How do I clear the focus in a text box?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-296
fileName: faqs-arkui-296
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:47:07"
---
# How do I clear the focus in a text box?

You can use the [clearFocus](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-focuscontroller#clearfocus12) method of **FocusController** to clear the focus and close the soft keyboard. The sample code is as follows:

```
this.getUIContext().getFocusController().clearFocus()
```

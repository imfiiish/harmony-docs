---
title: "How do I register custom fonts? How do I obtain font resources from the storage path?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-47
fileName: faqs-arkui-47
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:46:58"
---
# How do I register custom fonts? How do I obtain font resources from the storage path?

To use custom fonts in your project: Store the custom font files in the project directory, register the fonts using the **registerFont** API in the code, and use the **fontFamily** attribute in the text component to reference the custom font.

To reference custom font resources, the **$rawfile** mode is recommended. The resources must be stored in the **resources/rawfile** directory.

To obtain font resources, refer to the following sample code:

```
this.getUIContext().getFont().registerFont({
  familyName: 'Gealova',
  familySrc: $rawfile('font/gealova.otf')
})
```

**Reference**

[@ohos.font (Custom Font Registration)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-font)

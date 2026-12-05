---
title: "How do I obtain dark color values using getColorSync(resource) in dark mode?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-354
fileName: faqs-arkui-354
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:47:08"
---
# How do I obtain dark color values using getColorSync(resource) in dark mode?

There are two methods:

1. Pass the resource ID.
  ```
  this.getUIContext().getHostContext()?.resourceManager.getColorSync($r('app.color.xxx').id);
  ```
2. Add configurations in the module.json5 file of the package with a directory that includes the dark qualifier.
  ```
  "metadata": [
    {
      "name": "ContextResourceConfigLoadFromParentTemp",
      "value": "true"
    }
  ],
  ```

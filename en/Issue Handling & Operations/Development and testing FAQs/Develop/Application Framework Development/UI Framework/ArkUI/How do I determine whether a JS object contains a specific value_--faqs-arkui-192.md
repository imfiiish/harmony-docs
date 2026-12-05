---
title: "How do I determine whether a JS object contains a specific value?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-192
fileName: faqs-arkui-192
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:47:05"
---
# How do I determine whether a JS object contains a specific value?

Use **Object.values(*objectName*).indexOf(*valueToCheck*)**. If **-1** is returned, the corresponding value is not included. Otherwise, the corresponding value is included.

```
var res = array.indexOf(val)
```

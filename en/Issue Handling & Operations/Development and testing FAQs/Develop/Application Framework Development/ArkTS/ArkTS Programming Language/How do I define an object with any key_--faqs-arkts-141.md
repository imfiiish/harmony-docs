---
title: "How do I define an object with any key?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkts-141
fileName: faqs-arkts-141
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > ArkTS > ArkTS Programming Language"
updated: "2026-05-15 01:47:04"
---
# How do I define an object with any key?

You can use the Record type, which has as many type parameters as there are attributes, as shown in the following example:

```
const asd: Record<string, number | string> = {
  'name': 'xc',
  'age': 29
}
```

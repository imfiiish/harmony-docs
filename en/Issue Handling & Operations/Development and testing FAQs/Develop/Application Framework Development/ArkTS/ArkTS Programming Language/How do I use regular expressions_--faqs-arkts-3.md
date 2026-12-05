---
title: "How do I use regular expressions?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkts-3
fileName: faqs-arkts-3
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > ArkTS > ArkTS Programming Language"
updated: "2026-05-15 01:46:48"
---
# How do I use regular expressions?

Use new **RegExp()** to define a regular expression.

```
const reg = new RegExp('ba');
```

Then, use the **test()** method to check whether a string matches. If the string contains matched value, **true** is returned. Otherwise, **false** is returned.

```
const res = reg.test('bar');
console.info('result', res);
```

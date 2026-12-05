---
title: "How do I set numbers to be displayed with currency separators?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-localization-8
fileName: faqs-localization-8
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > Accessibility and Localization > Localization"
updated: "2026-05-15 01:46:49"
---
# How do I set numbers to be displayed with currency separators?

You can use **NumberFormat()** to set the number format to be displayed.

```
let numberFormat = new Intl.NumberFormat('zh-CN');
console.info(`numfmt: ${numberFormat.format(1000000)}`);
```

**Reference**

[NumberFormat](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-intl#numberformat)

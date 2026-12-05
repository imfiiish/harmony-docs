---
title: "How do I Implement a capability similar to Java reflection?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkts-62
fileName: faqs-arkts-62
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > ArkTS > ArkTS Programming Language"
updated: "2026-05-15 01:46:56"
---
# How do I Implement a capability similar to Java reflection?

You can use [dynamic import](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-dynamic-import#implementation-of-dynamic-import) to implement such a capability. For details, see the code snippet below.

```
import('./module').then(
  module => {
    const t = module.DataTable.tagName();
  });
```

```
export class DataTable {
  constructor() {
  }
  static tagName(){
    return 'data-table'
  }
}
```

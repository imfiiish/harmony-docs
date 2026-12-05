---
title: "How do I traverse JSON objects?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkts-111
fileName: faqs-arkts-111
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > ArkTS > ArkTS Programming Language"
updated: "2026-05-15 01:47:03"
---
# How do I traverse JSON objects?

Refer to the code snippet below.

```
import { ArrayList } from '@kit.ArkTS';

interface Winner { num: number };
let tmpStr: Record<string, Winner> = JSON.parse('{ "0": {"num": 1}, "1": {"num": 2} }');
const arrayList: ArrayList<Winner> = new ArrayList();
Object.entries(tmpStr).forEach((item) => {
  const value = item[1];
  arrayList.add(value);
})
```

---
title: "Does ArkTS support multiple inheritance?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkts-95
fileName: faqs-arkts-95
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > ArkTS > ArkTS Programming Language"
updated: "2026-05-15 01:47:01"
---
# Does ArkTS support multiple inheritance?

ArkTS supports multiple inheritance for APIs and single inheritance for classes. Refer to the code snippet below.

```
class TestClassA {
  address: string = '';
}

class TestClassB {
  name: string = '';
}

// report errors: Classes can only extend a single class.
// class TestClassC extends TestClassA, TestClassB {
// }

interface AreaSize {
  calculateAreaSize(): number;
}

interface Cal {
  Sub(a: number, b: number): number;
}

interface Area extends AreaSize, Cal {
  areaName: string;
  length: number;
  width: number;
}
```

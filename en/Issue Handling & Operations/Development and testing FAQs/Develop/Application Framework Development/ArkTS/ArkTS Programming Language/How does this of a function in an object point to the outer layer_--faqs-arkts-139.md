---
title: "How does this of a function in an object point to the outer layer?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkts-139
fileName: faqs-arkts-139
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > ArkTS > ArkTS Programming Language"
updated: "2026-05-15 01:47:04"
---
# How does this of a function in an object point to the outer layer?

You can use the arrow function for this purpose. The sample code is as follows:

```
interface T {
  start: () => number
}
@Component
struct PointingOuterLayer {
  @State num: number = 1
  obj: T = {
    start: () => {
      return this.num
    }
  }
```

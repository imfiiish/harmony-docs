---
title: "How do I specify some attributes of an object for serialization?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkts-128
fileName: faqs-arkts-128
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > ArkTS > ArkTS Programming Language"
updated: "2026-05-15 01:47:03"
---
# How do I specify some attributes of an object for serialization?

Use [JSON.stringify()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-json#jsonstringify). In **stringify(value: Object, replacer?: (number | string)[] | null, space?: string | number): string**, when **replacer** is an array, only the attribute names in the array are serialized to the final JSON string. When this parameter is null or is not included, all attributes of the object are serialized.

The code snippet is as follows:

```
import { JSON } from '@kit.ArkTS';

interface Person {
  name: string;
  age: number;
  city: string;
}

let obj: Person = { name: 'John', age: 30, city: 'ChongQing' };

@Entry
@Component
struct JSONDemo {
  @State str: string = 'to json';

  build() {
    Row() {
      Column() {
        Button(this.str)
          .onClick(() => {
            let jsonStr1 = JSON.stringify(obj); // All attributes are serialized
            console.info('jsonStr1: ', jsonStr1); // jsonStr1: {"name":"John","age":30,"city":"ChongQing"}
            let jsonStr2 = JSON.stringify(obj, ['name']); // Specify the name attribute and serialize it
            console.info('jsonStr2: ', jsonStr2); // jsonStr2: {"name":"John"}
          })
      }
      .width('100%')
    }
    .height('100%')
  }
}
```

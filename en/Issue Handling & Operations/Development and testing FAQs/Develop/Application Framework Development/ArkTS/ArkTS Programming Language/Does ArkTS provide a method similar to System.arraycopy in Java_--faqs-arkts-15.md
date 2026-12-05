---
title: "Does ArkTS provide a method similar to System.arraycopy in Java?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkts-15
fileName: faqs-arkts-15
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > ArkTS > ArkTS Programming Language"
updated: "2026-05-15 01:46:49"
---
# Does ArkTS provide a method similar to System.arraycopy in Java?

You can use **buffer.concat()** to copy the content in an array to a new buffer object and return the result. The code snippet is as follows:

```
import { buffer } from '@kit.ArkTS';

let buf1 = buffer.from("1234");
let buf2 = buffer.from("abcd");
let buf = buffer.concat([buf1, buf2]);
console.info(buf.toString('hex'));
// Output result:3132333461626364
```

**Reference**

[buffer.concat](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-buffer#bufferconcat)

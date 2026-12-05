---
title: "How do I pass parameters using the command lines and obtain them using the extension plugin of Hvigor during compiling?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-compiling-and-building-79
fileName: faqs-compiling-and-building-79
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Compilation and Build"
updated: "2026-05-15 01:46:38"
---
# How do I pass parameters using the command lines and obtain them using the extension plugin of Hvigor during compiling?

Use the **hvigor** command:

```
 > hvigorw -s -p key1=value2222
```

To obtain the passed parameters, refer to the following sample code snippet:

```
// hvigorfile.ts
import { harTasks } from '@ohos/hvigor-ohos-plugin';
import { hvigor } from '@ohos/hvigor';

export default {
    system: harTasks,  /* Built-in plugin of Hvigor. It cannot be modified. */
    plugins:[]         /* Custom plugin to extend the functionality of Hvigor. */
}
console.log('value===', hvigor.getParameter().getExtParam('key1'));
```

---
title: "How do I write the compilation script of the HAR file?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-compiling-and-building-64
fileName: faqs-compiling-and-building-64
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Compilation and Build"
updated: "2026-05-15 01:46:37"
---
# How do I write the compilation script of the HAR file?

Write the following code in the **hvigorfile.ts** file in the **entry** directory:

```
import { harTasks } from '@ohos/hvigor-ohos-plugin';

function harTask(): HvigorPlugin {
    return {
        pluginId: 'harTask',
        apply(node: HvigorNode) {
            console.log('hello harTasks!');
        }
    }
}

export default {
    system: harTasks,
    plugins: [harTask()]
}
```

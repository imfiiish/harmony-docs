---
title: "How do I obtain an operable file directory on the native side?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-ndk-38
fileName: faqs-ndk-38
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > NDK > NDK Development"
updated: "2026-05-15 01:46:58"
---
# How do I obtain an operable file directory on the native side?

There is no native API for directly obtaining file directories. You can obtain the path information from ArkTS and pass it to native.

Sample code:

```
import { common } from '@kit.AbilityKit';

const context = AppStorage.get("context") as UIContext;
let hostContext = context.getHostContext() as common.UIAbilityContext;
let filesDir = hostContext.filesDir;
```

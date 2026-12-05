---
title: "Does ArkTS support anonymous classes?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkts-97
fileName: faqs-arkts-97
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > ArkTS > ArkTS Programming Language"
updated: "2026-05-15 01:47:01"
---
# Does ArkTS support anonymous classes?

ArkTS does not support anonymous classes. Use nested classes instead.

The type of an object created using an anonymous class is unknown. This conflicts with the ArkTS rule [Structural Typing Is Not Supported](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/typescript-to-arkts-migration-guide#structural-typing-is-not-supported-1) and the type of object literals. The restriction is to minimize the performance overhead at runtime. Therefore, explicitly declare the class type.

**Reference**

[Class Literals Are Not Supported](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/typescript-to-arkts-migration-guide#class-literals-are-not-supported)

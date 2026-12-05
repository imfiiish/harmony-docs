---
title: "Does ArkTS support destructing?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkts-80
fileName: faqs-arkts-80
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > ArkTS > ArkTS Programming Language"
updated: "2026-05-15 01:46:59"
---
# Does ArkTS support destructing?

ArkTS is a statically typed language and does not support destructing. Destructing is a dynamic feature that depends on structural compatibility of objects, and the names in the destructing statement must be the same as the property names in the objects.

- Destructing assignments are not supported. As an alternative, you can use temporary variables to achieve similar results.
- Variable declaration through destructing is not supported either. The names in the destructing statement should match the property names in the object being destructed.
- Function declaration with parameter destructing is not supported. In ArkTS, arguments must be directly passed to functions and mapped to parameters.

**Reference**

[TypeScript to ArkTS Cookbook](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/typescript-to-arkts-migration-guide)

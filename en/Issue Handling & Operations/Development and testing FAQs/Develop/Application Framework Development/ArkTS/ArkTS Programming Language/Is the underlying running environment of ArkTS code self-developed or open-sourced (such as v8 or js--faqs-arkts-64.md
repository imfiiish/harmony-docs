---
title: "Is the underlying running environment of ArkTS code self-developed or open-sourced (such as v8 or jscore)? Is the same running environment reused for React Native code?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkts-64
fileName: faqs-arkts-64
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > ArkTS > ArkTS Programming Language"
updated: "2026-05-15 01:46:56"
---
# Is the underlying running environment of ArkTS code self-developed or open-sourced (such as v8 or jscore)? Is the same running environment reused for React Native code?

1. The system uses ArkCompiler and the runtime environment to execute the bytecode in the application package. The bytecode is generated after the ArkTS, TS, or JS source code is compiled using the ArkCompiler toolchain.

2. For React Native, the JS source code runs on the V8 engine provided by the system.

---
title: "How do I directly call ArkTS APIs in a C++ child thread on the native side without triggering callbacks on the ArkTS side?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-ndk-8
fileName: faqs-ndk-8
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > NDK > Function Flow Runtime"
updated: "2026-05-15 01:46:47"
---
# How do I directly call ArkTS APIs in a C++ child thread on the native side without triggering callbacks on the ArkTS side?

Currently, the only supported approach is to trigger a native method from the ArkTS side and then call back to an ArkTS API.

**Reference**

[Typical Scenarios of Node-API](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/napi-scenarios)

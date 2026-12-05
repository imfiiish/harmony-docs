---
title: "How do I distinguish the ArrayBuffer and Uint8Array objects created by ArkTS in native code?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-ndk-13
fileName: faqs-ndk-13
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > NDK > NDK Development"
updated: "2026-05-15 01:46:52"
---
# How do I distinguish the ArrayBuffer and Uint8Array objects created by ArkTS in native code?

**Question**

How do I distinguish the **ArrayBuffer** and **Uint8Array** objects created by ArkTS in native code?

**Answer**

1. Use napi_is_arraybuffer to check whether the given object is an ArrayBuffer. If yes, true is returned.
2. Use napi_is_typedarray to check whether the given object is a Uint8Array. If yes, true is returned.

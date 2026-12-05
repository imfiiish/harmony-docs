---
title: "What is the thread relationship between native code and ArkTS code, and are there any restrictions on the thread usage?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-ndk-54
fileName: faqs-ndk-54
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > NDK > Function Flow Runtime"
updated: "2026-05-15 01:46:50"
---
# What is the thread relationship between native code and ArkTS code, and are there any restrictions on the thread usage?

**Question**

1. Is the code for calling ArkTS APIs on the main page and native APIs loaded in the same thread?
2. What is the maximum number of threads supported by the native side?

**Answer**

Both the ArkTS API code and native API code called by the application run in the ArkTS main thread. On the native side, you can distribute tasks to the TaskPool thread pool. The TaskPool dynamically adjusts the number of threads based on the hardware conditions and task load to ensure that high-priority tasks are executed in a timely manner.

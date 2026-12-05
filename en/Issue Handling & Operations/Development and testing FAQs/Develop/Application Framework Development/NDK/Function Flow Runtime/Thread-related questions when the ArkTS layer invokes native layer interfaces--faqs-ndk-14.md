---
title: "Thread-related questions when the ArkTS layer invokes native layer interfaces"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-ndk-14
fileName: faqs-ndk-14
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > NDK > Function Flow Runtime"
updated: "2026-05-15 01:46:47"
---
# Thread-related questions when the ArkTS layer invokes native layer interfaces

**Question**

1. Is the native layer code of an interface executed in the main thread when the interface is invoked in a button click event on the ArkTS layer?
2. When the logic of other SO libraries is called at the native layer, a callback is triggered in the main thread. Is there a method to switch back to the original thread during the callback?

**Answer**

1. When a native interface is called in a button click event, the code at the native layer is executed in the main thread.
2. If you need to switch back to a specific thread during the callback, use the inter-thread communication mechanism, such as message queue and event triggering (sending messages or events to the target thread to trigger the target thread to execute processing logic).

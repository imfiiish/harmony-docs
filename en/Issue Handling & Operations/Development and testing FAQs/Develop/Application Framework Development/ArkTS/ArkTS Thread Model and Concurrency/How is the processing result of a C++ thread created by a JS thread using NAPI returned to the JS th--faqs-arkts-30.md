---
title: "How is the processing result of a C++ thread created by a JS thread using NAPI returned to the JS thread?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkts-30
fileName: faqs-arkts-30
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > ArkTS > ArkTS Thread Model and Concurrency"
updated: "2026-05-15 01:46:50"
---
# How is the processing result of a C++ thread created by a JS thread using NAPI returned to the JS thread?

Use **napi_create_threadsafe_function** to create a function that can be called by any thread in the JS thread. Call **napi_call_threadsafe_function** in the C++ thread to return the result to the main thread.

**Reference**

[Thread Safety Development Using Node-API](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/use-napi-thread-safety)

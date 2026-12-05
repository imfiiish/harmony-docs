---
title: "Does napi_env on the native side support delayed or asynchronous calls?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-ndk-75
fileName: faqs-ndk-75
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > NDK > Function Flow Runtime"
updated: "2026-05-15 01:46:51"
---
# Does napi_env on the native side support delayed or asynchronous calls?

**Question**

1. For a C++ object corresponding to the same ArkTS thread, will there be any issues if the env information is saved and used after some time?
2. What will happen when the ArkTS sides call an NAPI function to register an ArkTS function and then the NAPI layer delays or asynchronously calls the registered function? (Holding a reference to this function with napi_create_reference.)

**Answer**

1. Save the environment variable (env) of the main thread. Using env in the main thread at any time will not cause an error, because it is used in the same thread.
2. Regardless of a delayed call or an asynchronous call, as long as the call is in the main thread, no error will occur.

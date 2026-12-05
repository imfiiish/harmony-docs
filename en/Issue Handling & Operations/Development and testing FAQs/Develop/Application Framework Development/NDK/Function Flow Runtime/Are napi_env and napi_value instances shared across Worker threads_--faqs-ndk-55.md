---
title: "Are napi_env and napi_value instances shared across Worker threads?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-ndk-55
fileName: faqs-ndk-55
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > NDK > Function Flow Runtime"
updated: "2026-05-15 01:46:50"
---
# Are napi_env and napi_value instances shared across Worker threads?

**Question**

Are instances such as **napi_env** and **napi_value** shared among Worker threads? If these objects are statically held on the native side and both the main thread and Worker thread access them, would a conflict occur?

**Answer**

Instances such as **napi_env** and **napi_value** are not shared among Worker threads. If these objects are statically held in C++ and both the main thread and Worker thread access them, a conflict occurs. To avoid this problem, you are advised to use independent **napi_env** and **napi_value** instances in each Worker, instead of statically holding them in C++ code.

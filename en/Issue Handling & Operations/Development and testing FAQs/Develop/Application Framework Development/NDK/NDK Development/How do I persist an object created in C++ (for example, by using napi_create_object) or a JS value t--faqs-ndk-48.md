---
title: "How do I persist an object created in C++ (for example, by using napi_create_object) or a JS value to be passed as a parameter? How do I implement automatic increment and decrement of the reference count?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-ndk-48
fileName: faqs-ndk-48
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > NDK > NDK Development"
updated: "2026-05-15 01:47:01"
---
# How do I persist an object created in C++ (for example, by using napi_create_object) or a JS value to be passed as a parameter? How do I implement automatic increment and decrement of the reference count?

To hold an object persistently, use **napi_create_reference** to create a strong reference and then save the reference for use. To destroy a reference, use **napi_delete_reference**. To increment the reference count, use **napi_reference_ref**; to decrement the reference count, use **napi_reference_unref**.

**Reference**

[Performing Lifecycle Management Using Node-API](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/use-napi-life-cycle)

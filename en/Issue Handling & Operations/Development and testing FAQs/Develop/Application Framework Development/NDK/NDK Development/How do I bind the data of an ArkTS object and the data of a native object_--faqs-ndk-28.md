---
title: "How do I bind the data of an ArkTS object and the data of a native object?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-ndk-28
fileName: faqs-ndk-28
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > NDK > NDK Development"
updated: "2026-05-15 01:46:56"
---
# How do I bind the data of an ArkTS object and the data of a native object?

To bind the data of an ArkTS object and a native object, call the constructor declared at the native side from the ArkTS side to construct an object, parse the parameters of the constructor at the native side, and return the object to the ArkTS side. When **napi_wrap** is used to bind an ArkTS object and a native object, you can transfer **nullptr** in the last parameter of **napi_wrap()**. In this case, the created **napi_ref** is a weak reference, which is managed by the system and does not need manual release. If **napi_wrap()** needs to receive the created **napi_ref**, the last parameter is not **nullptr**. In this case, the returned **napi_ref** is a strong reference and needs to be manually released by calling **napi_remove_wrap()**. Otherwise, memory leaks may occur.

**Reference**

[Wrapping a Native Object in an ArkTS Object](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/use-napi-object-wrap)

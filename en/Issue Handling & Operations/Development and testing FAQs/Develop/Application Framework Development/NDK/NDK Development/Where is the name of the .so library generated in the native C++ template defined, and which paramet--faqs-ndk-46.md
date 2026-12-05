---
title: "Where is the name of the .so library generated in the native C++ template defined, and which parameters must match the module name?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-ndk-46
fileName: faqs-ndk-46
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > NDK > NDK Development"
updated: "2026-05-15 01:47:00"
---
# Where is the name of the .so library generated in the native C++ template defined, and which parameters must match the module name?

The case of the module name to import must be the same as that registered. For example, if the module name is **entry**, the .so file name must be **libentry.so**, and the **nm_modname** field in **napi_module** must be entry. When importing the module in ArkTS, use **import xxx from 'libentry.so'**.

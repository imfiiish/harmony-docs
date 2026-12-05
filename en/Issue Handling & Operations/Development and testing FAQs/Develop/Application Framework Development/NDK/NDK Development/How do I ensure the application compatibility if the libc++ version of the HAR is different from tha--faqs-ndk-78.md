---
title: "How do I ensure the application compatibility if the libc++ version of the HAR is different from that of the project?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-ndk-78
fileName: faqs-ndk-78
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > NDK > NDK Development"
updated: "2026-05-15 01:47:03"
---
# How do I ensure the application compatibility if the libc++ version of the HAR is different from that of the project?

**Question**

What happens if the libc++ version of the HAR is different from that of the project?

**Answer**

For the HAR:

If the ohpm version is 1.5 or later and the project depends on different versions of a third-party library, the latest version will be installed. For details, see [resolve_conflict](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpmrc#section368717475562).

For the SDK:

The libc++ library to be imported to the SDK depends on the SDK packaging policy. The libc++ libraries of different versions may exist in different SDKs. You can specify the libc++ library to be linked.

You can use the **set(CMAKE_CXX_STANDARD xxx)** method to specify the version. For details, see [How do I change the C++ version supported by a project?](https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-ndk-9).

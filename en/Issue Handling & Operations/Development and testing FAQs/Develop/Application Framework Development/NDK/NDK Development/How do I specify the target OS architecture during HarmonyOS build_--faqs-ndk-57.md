---
title: "How do I specify the target OS architecture during HarmonyOS build?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-ndk-57
fileName: faqs-ndk-57
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > NDK > NDK Development"
updated: "2026-05-15 01:47:01"
---
# How do I specify the target OS architecture during HarmonyOS build?

**Question**

In webrtc gn, **binary_prefix** is used to determine the architecture of the build tool. How do I set the target architecture for HarmonyOS?

**Answer**

You can use **-target** to set the target OS architecture. **--target aarch64-linux-ohos** and **--target arm-linux-ohos** correspond to the 64-bit and 32-bit architectures, respectively.

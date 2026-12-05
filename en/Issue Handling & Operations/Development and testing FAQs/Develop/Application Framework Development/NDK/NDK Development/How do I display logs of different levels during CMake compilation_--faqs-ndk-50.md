---
title: "How do I display logs of different levels during CMake compilation?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-ndk-50
fileName: faqs-ndk-50
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > NDK > NDK Development"
updated: "2026-05-15 01:47:01"
---
# How do I display logs of different levels during CMake compilation?

In the **hvigor/hvigor-config.json5** file, set the value of **level** in the **logging** field. The level can be **debug**, **info**, **warn**, or **error**. Then, in the **run** window, you can view the log information printed by the **message** method in the **CMakeLists.txt** file.

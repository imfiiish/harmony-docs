---
title: "How does a HAR file reference a .so file which locates in another HAR file?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-compiling-and-building-56
fileName: faqs-compiling-and-building-56
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Compilation and Build"
updated: "2026-05-15 01:46:37"
---
# How does a HAR file reference a .so file which locates in another HAR file?

You can export the .so library to the **libs** directory and add the following code to the **CMakeLists.txt** file. For example, a **libnativeSub.so** is added to the .har file in the sample code.

```
target_link_directories(entry PUBLIC ${CMAKE_CURRENT_SOURCE_DIR}/../../../libs/${OHOS_ARCH}/)
target_link_libraries(entry PUBLIC libace_napi.z.so libc++.a libnativeSub.so)
```

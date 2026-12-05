---
title: "How do I import the header file deviceinfo.h on the native side?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-ndk-44
fileName: faqs-ndk-44
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > NDK > NDK Development"
updated: "2026-05-15 01:46:59"
---
# How do I import the header file deviceinfo.h on the native side?

**Symptom**

After the **deviceinfo.h** file is included in the C++ file, it cannot be found during compilation. The log indicates that the deviceinfo library is not linked.

**Solution**

Currently, the public SDK does not contain the **deviceinfo.h** header file. This header file can be used only in the full SDK. In addition, the header file can be found only after the **libdeviceinfo_ndk.z.so** library is added to **CMakeLists.txt** as follows:

```
# CMakeLists.txt
# ...
target_link_libraries(cpplib PUBLIC libace_napi.z.so libdeviceinfo_ndk.z.so)
```

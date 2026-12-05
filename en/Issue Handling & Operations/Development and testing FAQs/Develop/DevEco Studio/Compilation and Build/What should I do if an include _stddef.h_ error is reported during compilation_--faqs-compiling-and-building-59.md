---
title: "What should I do if an include <stddef.h> error is reported during compilation?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-compiling-and-building-59
fileName: faqs-compiling-and-building-59
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Compilation and Build"
updated: "2026-05-15 01:46:37"
---
# What should I do if an include <stddef.h> error is reported during compilation?

**Symptom**

An error is reported during compilation when the C code contains **<stddef.h>**:

lib/clang/15.0.4/include/stddef. h:74:24: error: typedef redefinition with different types ('unsigned short" vs 'unsigned int")typedef*WCHAR_TYPE* _ wchar_t;… 10/native/sysroot/us/include/aarch64-linux-ohos/bits/alltypes.h:15:18: note: previous definition is here typedef unsigned wchar_t.

**Solution**

Delete the **-fshort-wchar** parameter from **TARGET_COMPILE_OPTIONS** in the **CMakeLists.txt** file.

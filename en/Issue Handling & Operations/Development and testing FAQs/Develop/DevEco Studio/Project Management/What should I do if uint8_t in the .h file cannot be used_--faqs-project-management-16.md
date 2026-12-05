---
title: "What should I do if uint8_t in the .h file cannot be used?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-project-management-16
fileName: faqs-project-management-16
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Project Management"
updated: "2026-05-15 01:46:27"
---
# What should I do if uint8_t in the .h file cannot be used?

**Solution**

1. Modify the import header file in C++ as follows:
  ```
  #ifdef __cplusplus
  extern "C" {
  #endif
  #include "MGDolphinTOTP.h"
  #include "MGDolphinTOTPsha1.h"
  #ifdef __cplusplus}
  #endif
  ```
2. Add the .c file to the CMakeLists.txt file for compilation.
  add_library(entry SHARED hello.cpp NapiTest.cpp MGDolphinTOTP.c MGDolphinTOTPSha1.c)

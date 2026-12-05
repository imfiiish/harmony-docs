---
title: ".h文件中uint8_t无法使用如何解决"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-project-management-16
fileName: faqs-project-management-16
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Studio > 工程管理"
updated: "2026-10-27 03:14:44"
---
# .h文件中uint8_t无法使用如何解决

**解决措施**

1. 在CPP导入头文件修改如下：
  ```
  #ifdef __cplusplus
  extern “C” {
  #endif
  #include “MGDolphinTOTP.h”
  #include “MGDolphinTOTPsha1.h”
  #ifdef __cplusplus}
  #endif
  ```
2. CMakeLists.txt 中需要增加 .c 文件进行编译 ：
  add_library(entry SHARED hello.cpp NapiTest.cpp MGDolphinTOTP.c MGDolphinTOTPSha1.c)

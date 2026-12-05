---
title: "How do I add the debug declaration in native code?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-ndk-12
fileName: faqs-ndk-12
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > NDK > NDK Development"
updated: "2026-05-15 01:46:52"
---
# How do I add the debug declaration in native code?

**Symptom**

Although **{ "name": "debug", "externalNativeOptions": { "arguments": "-DDEBUG=1" } }** is added to the **buildOptionSet** field or **-DDEBUG=1** is set in **buildOption.externalNativeOptions.arguments** in the **build-profile.json5** file of the library to build, the statement in **#ifdef DEBUG** is not executed during the compilation of a debug build.

**Solution**

1. Add the following statement to the **CMakeLists.txt** file:

```
if(CMAKE_BUILD_TYPE STREQUAL Debug)
    add_definitions(-D_DEBUG)
endif()
```

2. Add the following code to the C++ file.

```
# include "napi/native_api.h" 
# include "hilog/log.h" 
# define LOG_TAG "Pure" 
 
static napi_value DefDebug(napi_env env, napi_callback_info info) { 
#ifdef _DEBUG 
    OH_LOG_INFO(LOG_APP, "debug enter Project"); 
#else 
    OH_LOG_INFO(LOG_APP, "release enter Project"); 
#endif 
    return nullptr; 
}
```

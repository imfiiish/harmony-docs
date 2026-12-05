---
title: "How do I obtain the module version information from the CMakeLists file?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-ndk-60
fileName: faqs-ndk-60
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > NDK > NDK Development"
updated: "2026-05-15 01:47:02"
---
# How do I obtain the module version information from the CMakeLists file?

**Question**

The version of a HAR module is set to **1.0.0** in **oh-package.json5**. The module contains C++ code, and the content of a file varies according to the version. Therefore, the file used in the build varies with the version. The **CMAKE_VERSION** variable can be used to obtain the CMake version information, but cannot obtain the HAR version information. How do I obtain the version in the **oh-package.json5** file of the HAR module in **CMakeLists** to match the .cpp file?

**Answer**

You can convert the JSON string and compare it with the version number.

```
cmake_minimum_required(VERSION 3.4.1)
project(CmakeModuleInfo)

set(JSON_FILE_PATH ${CMAKE_CURRENT_SOURCE_DIR}/../../../oh-package.json5)
file(READ ${JSON_FILE_PATH} JSON_STRING)
message("json string:${JSON_STRING}")
if("${JSON_STRING}" MATCHES "1.0.0")
set(SRC_LIST napi_init.cpp)
else()
set(SRC_LIST hello.cpp)
endif()
message("src_file:${SRC_LIST}")

set(NATIVERENDER_ROOT_PATH ${CMAKE_CURRENT_SOURCE_DIR})
include_directories(${NATIVERENDER_ROOT_PATH}
                    ${NATIVERENDER_ROOT_PATH}/include)

add_library(entry SHARED ${SRC_LIST})
target_link_libraries(entry PUBLIC libace_napi.z.so)
```

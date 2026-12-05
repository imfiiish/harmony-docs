---
title: "Configuring NAPI for Your Project"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-compiling-the-napi
fileName: cannkit-compiling-the-napi
lang: en
section: "Guides and API references > Guides > AI > CANN Kit > On-device Deployment > App Integration"
updated: "2026-12-02 11:46:43"
---
# Configuring NAPI for Your Project

When compiling the HAP, add build dependencies **libneural_network_core.so** and **libhiai_foundation.so** in the NDK for the .so files at the NAPI layer.

#### Including Header Files

Include the header files of [NNCore](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-neuralnetworkruntime) and [CANN Kit](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit-hiai-aipp-param-8h) as required.

```
#include "neural_network_runtime/neural_network_core.h"
#include "CANNKit/hiai_options.h"
```

#### Compiling CMakeLists.txt

The sample code for compiling **CMakeLists.txt** is as follows:

```
# the minimum version of CMake.
cmake_minimum_required(VERSION 3.4.1)
project(CANNDemo)

set(NATIVERENDER_ROOT_PATH ${CMAKE_CURRENT_SOURCE_DIR})

include_directories(${NATIVERENDER_ROOT_PATH}
                    ${NATIVERENDER_ROOT_PATH}/include)

include_directories(${HMOS_SDK_NATIVE}/sysroot/usr/lib)
FIND_LIBRARY(cann-lib hiai_foundation)

add_library(entry SHARED Classification.cpp HIAIModelManager.cpp)

target_link_libraries(entry PUBLIC libace_napi.z.so
    libhilog_ndk.z.so
    librawfile.z.so
    ${cann-lib}
    libneural_network_core.so
    )
```

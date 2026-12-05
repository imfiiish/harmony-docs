---
title: "Overview"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/build-with-ndk-overview
fileName: build-with-ndk-overview
lang: en
section: "Guides and API references > Guides > NDK Development > Building an NDK Project"
updated: "2026-12-02 11:46:52"
---
# Overview

HarmonyOS NDK uses CMake as the default build system. The NDK package includes the base configuration file [hmos.toolchain.cmake](#introduction-to-hmostoolchaincmake), which is compliant with the HarmonyOS toolchain and predefines CMake variables to simplify your configuration.

Common NDK project build methods include:

- Building from source
  There are different ways to build from source:
  - Use the C++ app template provided by DevEco Studio and [compile and build with DevEco Studio](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/build-with-ndk-ide)
  - [Compile and build using command-line CMake](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/build-with-ndk-cmake)
- [Build with prebuilt libraries](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/build-with-ndk-prebuilts)

This section uses specific examples to describe how to use the NDK in a native project and how to write CMake scripts to build an NDK project.

#### Introduction to hmos.toolchain.cmake

**hmos.toolchain.cmake** is the toolchain script provided by the HarmonyOS NDK for CMake. It predefines the build parameters that need to be set for building HarmonyOS applications, such as the target of the cross compilation device and the link mode of C++ runtime libraries. These parameters can be passed in by running CMake commands to change the default compilation and linking behavior. The following table lists the common parameters in this file.

| Parameter | Type | Description |
| --- | --- | --- |
| OHOS_STL | c++_shared/c++_static | Link mode of libc++. Default value: **c++_shared** Available options are as follows: **c++_shared**: The native library dynamically links **libc++_shared.so**. **c++_static**: The native library links the static library **libc++_static.a**. Because some global variables are involved during C++ runtime, all native libraries must be linked to your application in the same mode. |
| OHOS_ARCH | armeabi-v7a/arm64-v8a/x86_64 | Target architecture for native cross compilation. Available options are as follows: **armeabi-v7a**, **arm64-v8a**, and **x86_64**. |

The preceding parameters control the cross compilation commands of Clang and generate proper command parameters.

- --The **--target={arch}-linux-ohos** parameter instructs the compiler to generate binary files that comply with HarmonyOS ABI in the corresponding architecture.
- --The **--sysroot={ndk_root}/sysroot** parameter notifies the compiler of the location of the HarmonyOS header files.

---
title: "Third-Party Library Adaptation"
source: https://developer.huawei.com/consumer/en/doc/doccenter-games/games-laya-adapt-third-library-0000002255894096
fileName: games-laya-adapt-third-library-0000002255894096
lang: en
section: "Development and testing > Game development > Games > HarmonyOS App - Game Zone > System Adaptation of Games > System Adaptation of Games Developed Using Laya"
updated: "2026-11-17 12:20:04"
---
# Third-Party Library Adaptation

A third-party library is a group of binary relocatable object code files that can be linked at compile time or runtime independently of an application. It is usually released by software authors for the convenience of release, replacement, or secondary development. In essence, a library is a binary form of executable code. Due to the differences in the nature of different operating systems, the binary code of libraries is incompatible. Therefore, the third-party library needs to be compiled for different operating systems.

#### Third-Party Library Compilation Modes

Third-party library integration and compilation mainly include source code integration mode and library file integration mode.

#### Source Code Integration Mode

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/32/v3/gtSz3AI_T9mGAbqNUrua-A/en-us_image_0000002382055085.png?HW-CC-KV=V1&HW-CC-Date=20261205T130655Z&HW-CC-Expire=31536000000&HW-CC-Sign=69E35BB7A888BFFDB7DEB7225210E306102CF5642EFD99A7F6DA1FEF6DD44894)

#### Library File Integration Mode

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/95/v3/kroefG0xRUWvcJ-Ur2qqIg/en-us_image_0000002382174797.png?HW-CC-KV=V1&HW-CC-Date=20261205T130655Z&HW-CC-Expire=31536000000&HW-CC-Sign=BC68445EBF636A9224FB311F94BA00AFB8C2B70F36F7722C2B1AF2F8B7D70DBE)

You can determine the integration mode by using the **add_library** method in the **CMakeLists.txt** file of the third-party library or by simply using the directory.

If the third-party library uses different platform folders to store the library files compiled by the platform, the library file integration mode is used. In library file integration mode, you need to use the HarmonyOS NDK to compile the third-party library. After the compilation is complete, add the HarmonyOS directory and save the library files to the HarmonyOS directory, as shown in the following figure.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/be/v3/0ICtbS2_QtWYUTO4_plg6w/en-us_image_0000002348294584.png?HW-CC-KV=V1&HW-CC-Date=20261205T130655Z&HW-CC-Expire=31536000000&HW-CC-Sign=8ADAAA8CD03EAAD84269FE4A29B1ABAAF99EB999C1C5F32D4F0DFA673F8A0EDD)

#### Compilation Guide

- Source code integration mode
  DevEco Studio uses the CMake build tool. You can integrate the source code by referring to the [CMake syntax](https://cmake.org/cmake/help/latest/index.html).
- Library file integration mode
  For third-party libraries running on HarmonyOS 5.0 or later, use the OHOS NDK for compilation. For details, please refer to [OHOS NDK Usage Guide](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/ndk-development-overview), which covers instructions for compiling CMake-built libraries, non-CMake-built libraries, and libraries with dependencies.
  After the game project is compiled, copy the compiled third-party library files to the corresponding directory of the game project.
  To help you improve the efficiency of adaptation to HarmonyOS 5.0 or later, the [HPKBUILD build script](https://gitee.com/han_jin_fei/lycium?_from=gitee_search), a C/C++ open-source library, is provided for HarmonyOS 5.0 or later to facilitate quick compilation, verification, and long-term maintenance. You can selectively use this open-source project. The **main** directory of this project contains the compilation scripts of each open-source third-party library that has been adapted to HarmonyOS 5.0 or later. Each open-source third-party library has its own compilation script directory, which contains the build description file (HPKBUILD) and the verification value (SHA512SUM) used to verify the official source package. Some third-party libraries have been patched due to platform differences. Therefore, some third-party library directories contain patch files. For details, please refer to the **libzip** directory.

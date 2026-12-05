---
title: "Third-Party Library Adaptation"
source: https://developer.huawei.com/consumer/en/doc/doccenter-games/games-2dx-adapt-third-library-0000002290527381
fileName: games-2dx-adapt-third-library-0000002290527381
lang: en
section: "Development and testing > Game development > Games > HarmonyOS App - Game Zone > System Adaptation of Games > System Adaptation of Games Developed Using Cocos2d-x"
updated: "2026-11-17 12:20:04"
---
# Third-Party Library Adaptation

A third-party library is a group of binary relocatable object code files that can be linked at compile time or runtime independently of an application. It is usually released by software authors for the convenience of release, replacement, or secondary development. In essence, a library is a binary form of executable code. Due to the differences in the nature of different operating systems, the binary code of libraries is incompatible. Therefore, the third-party library needs to be compiled for different operating systems.

#### Third-Party Library Compilation Modes

Third-party library integration and compilation mainly include source code integration mode and library file integration mode.

#### Source Code Integration Mode

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3c/v3/UzZ90QV1QbmTSQdoo7B7CA/en-us_image_0000002382055085.png?HW-CC-KV=V1&HW-CC-Date=20261205T130655Z&HW-CC-Expire=31536000000&HW-CC-Sign=B36C65620BACCE75548F34ED486A669B3A3A8D576B5F16CD20462C70150910FE)

#### Library File Integration Mode

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/53/v3/NvTdAmqnQNuh5b4VQqnm3g/en-us_image_0000002382174797.png?HW-CC-KV=V1&HW-CC-Date=20261205T130655Z&HW-CC-Expire=31536000000&HW-CC-Sign=6FF954078B74015C6512D4E155EA1F2E7208FFF0F3CF3BAC1C1491933B79A9B7)

You can determine the integration mode by using the **add_library** method in the **CMakeLists.txt** file of the third-party library or by simply using the directory.

If the third-party library uses different platform folders to store the library files compiled by the platform, the library file integration mode is used. In library file integration mode, you need to use the HarmonyOS NDK to compile the third-party library. After the compilation is complete, add the HarmonyOS directory and save the library files to the HarmonyOS directory, as shown in the following figure.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/32/v3/JbofImE8TZCcgew3iw1Z2g/en-us_image_0000002348294584.png?HW-CC-KV=V1&HW-CC-Date=20261205T130655Z&HW-CC-Expire=31536000000&HW-CC-Sign=E95E4C20F0953B0288619B025AC1085FC801CB6848F55FEDE61931ED6247069A)

#### Compilation Guide

- Source code integration mode
  DevEco Studio uses the CMake build tool. You can integrate the source code by referring to the [CMake syntax](https://cmake.org/cmake/help/latest/index.html).
- Library file integration mode
  For third-party libraries running on HarmonyOS 5.0 or later, use the OHOS NDK for compilation. For details, please refer to [OHOS NDK Usage Guide](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/ndk-development-overview), which covers instructions for compiling CMake-built libraries, non-CMake-built libraries, and libraries with dependencies.
  After the game project is compiled, copy the compiled third-party library files to the corresponding directory of the game project.
  To help you improve the efficiency of adaptation to HarmonyOS 5.0 or later, the [HPKBUILD build script](https://gitee.com/han_jin_fei/lycium?_from=gitee_search), a C/C++ open-source library, is provided for HarmonyOS 5.0 or later to facilitate quick compilation, verification, and long-term maintenance. You can selectively use this open-source project. The **main** directory of this project contains the compilation scripts of each open-source third-party library that has been adapted to HarmonyOS 5.0 or later. Each open-source third-party library has its own compilation script directory, which contains the build description file (HPKBUILD) and the verification value (SHA512SUM) used to verify the official source package. Some third-party libraries have been patched due to platform differences. Therefore, some third-party library directories contain patch files. For details, please refer to the **libzip** directory.

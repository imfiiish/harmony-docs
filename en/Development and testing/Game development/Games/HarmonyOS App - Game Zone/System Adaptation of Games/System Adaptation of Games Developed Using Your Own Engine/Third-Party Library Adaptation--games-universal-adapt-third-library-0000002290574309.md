---
title: "Third-Party Library Adaptation"
source: https://developer.huawei.com/consumer/en/doc/doccenter-games/games-universal-adapt-third-library-0000002290574309
fileName: games-universal-adapt-third-library-0000002290574309
lang: en
section: "Development and testing > Game development > Games > HarmonyOS App - Game Zone > System Adaptation of Games > System Adaptation of Games Developed Using Your Own Engine"
updated: "2026-11-17 12:20:04"
---
# Third-Party Library Adaptation

A third-party library is a group of binary relocatable object code files that can be linked at compile time or runtime independently of an application. It is usually released by software authors for the convenience of release, replacement, or secondary development. In essence, a library is a binary form of executable code. Due to the differences in the nature of different operating systems, the binary code of libraries is incompatible. Therefore, the third-party library needs to be compiled for different operating systems.

#### Third-Party Library Compilation Modes

Third-party library integration and compilation mainly include source code integration mode and library file integration mode.

#### Source Code Integration Mode

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/35/v3/7NAZjNr2SCeXIZHN-Eqjaw/en-us_image_0000002382055085.png?HW-CC-KV=V1&HW-CC-Date=20261205T130655Z&HW-CC-Expire=31536000000&HW-CC-Sign=69C2592A9A2175CA363F261DF69F7B629C26A83EBAC3BA9E8BCB11B226717B96)

Example of source code integration:

1. Add the files in include to the project and add the header file directory to CMakeLists.txt.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3e/v3/I4yF7TubTMK8JsYjGU7-IA/en-us_image_0000002401375257.png?HW-CC-KV=V1&HW-CC-Date=20261205T130655Z&HW-CC-Expire=31536000000&HW-CC-Sign=5EA7082B2E6ED94DD72846E741051A0065D9CB355FDE4755237D831E0FC7E407)
2. Compile the .cpp file by referring to the example in the source code to verify the function.
  ```
  // RapidJson.cpp
  #include "RapidJson.h"
  using namespace rapidjson; 
  void RapidJson::simpleDom() {
      // 1. Parse a JSON string into DOM.
      const char * json = "{\"project\":\"rapidjson\",\"stars\":10}";
      Document d;
      d.Parse(json);
              
      // 2. Modify it by DOM.
      Value & s = d["stars"];
      s.SetInt(s.GetInt() + 1);
              
      // 3. Stringify the DOM
      StringBuffer buffer;
      Writer < StringBuffer > writer(buffer);
      d.Accept(writer);
              
      OH_LOG_INFO(LOG_APP, "simpleDom result: %{public}s", buffer.GetString());
  }
  using namespace std; struct MyHandler {
      bool Null() {
          cout << "Null()" << endl;
          return true;
      }
      bool Bool(bool b) {
          cout << "Bool(" << boolalpha << b << ")" << endl;
          return true;
      }
      bool Int(int i) {
          cout << "Int(" << i << ")" << endl;
          return true;
      }
      bool Uint(unsigned u) {
          cout << "Uint(" << u << ")" << endl;
          return true;
      }
      bool Int64(int64_t i) {
          cout << "Int64(" << i << ")" << endl;
          return true;
      }
      bool Uint64(uint64_t u) {
          cout << "Uint64(" << u << ")" << endl;
          return true;
      }
      bool Double(double d) {
          cout << "Double(" << d << ")" << endl;
          return true;
      }
      bool RawNumber(const char * str, SizeType length, bool copy) {
          cout << "Number(" << str << ", " << length << ", " << boolalpha << copy << ")" << endl;
          return true;
      }
      bool String(const char * str, SizeType length, bool copy) {
          cout << "String(" << str << ", " << length << ", " << boolalpha << copy << ")" << endl;
          return true;
      }
      bool StartObject() {
          cout << "StartObject()" << endl;
          return true;
      }
      bool Key(const char * str, SizeType length, bool copy) {
          cout << "Key(" << str << ", " << length << ", " << boolalpha << copy << ")" <<  endl;
          return true;
      }
      bool EndObject(SizeType memberCount) {
          cout << "EndObject(" << memberCount << ")" << endl;
          return true;
      }
      bool StartArray() {
          cout << "StartArray()" << endl;
          return true;
      }
       bool EndArray(SizeType elementCount) {
          cout << "EndArray(" << elementCount << ")" << endl;
          return true;
      }
  }; 
  void RapidJson::simpleReader() {
      const char json[] = " { \"hello\" : \"world\", \"t\" : true , \"f\" : false, \"n\": null, \"i\":123, \"pi\": " 
                      "3.1416, \"a\":[1, 2, 3, 4] } ";
      MyHandler handler;
      Reader reader;
      StringStream ss(json);
      reader.Parse(ss, handler);
  }
  ```
  ```
  // RapidJson.h
  # ifndef VULKANANDJSON_RAPIDJSON_H
  # define VULKANANDJSON_RAPIDJSON_H
  #include "rapidjson/document.h"
  #include "rapidjson/writer.h"
  #include "rapidjson/stringbuffer.h"
  #include <iostream>
  #include "hilog/log.h"
  # undef LOG_DOMAIN# undef LOG_TAG# define LOG_DOMAIN 0x3200 // Global domain, which identifies the service domain.
  # define LOG_TAG "rapidJson" // Global tag, which identifies the module log tag.
  class RapidJson {
      public:
      void simpleDom();
      void simpleReader();
  };
  # endif //VULKANANDJSON_RAPIDJSON_H
  ```
  ```
  #CMakeLists.txt
  cmake_minimum_required(VERSION 3.4 .1)
  project(vulkanAndJson)
  set(NATIVERENDER_ROOT_PATH ${CMAKE_CURRENT_SOURCE_DIR})
  if (DEFINED PACKAGE_FIND_FILE)
      include($ {PACKAGE_FIND_FILE})
  endif()
  include_directories(${NATIVERENDER_ROOT_PATH}
                      ${NATIVERENDER_ROOT_PATH}/include)
   add_library(entry SHARED napi_init.cpp 
      RapidJson_t / RapidJson.cpp
  ) 
  target_link_libraries(entry PUBLIC libace_napi.z.so libhilog_ndk.z.so)
  ```

#### Library File Integration Mode

You can determine the integration mode by using the **add_library** method in the **CMakeLists.txt** file of the third-party library or by simply using the directory.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1f/v3/nkpZsdPeS9qWvNCPoEKBmA/en-us_image_0000002670469623.png?HW-CC-KV=V1&HW-CC-Date=20261205T130655Z&HW-CC-Expire=31536000000&HW-CC-Sign=53AAF88FBFDEF7B79A7313390AC34780A6E6B7A4B0F322C454373B58A1774228)

If the third-party library uses different platform folders to store the library files compiled by the platform, the library file integration mode is used. In library file integration mode, you need to use the HarmonyOS NDK to compile the third-party library. After the compilation is complete, add the HarmonyOS directory and save the library files to the HarmonyOS directory, as shown in the following figure.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/21/v3/_Op2Yxd6RBCQCQfaBr1HaQ/en-us_image_0000002670470171.png?HW-CC-KV=V1&HW-CC-Date=20261205T130655Z&HW-CC-Expire=31536000000&HW-CC-Sign=6E545C854C6FD1EC471B7AEBEAD86C4F4597936B70BEE084598310DEA390DC3B)

#### Compilation Guide

- Source code integration mode
  DevEco Studio uses the CMake build tool. You can integrate the source code by referring to the [CMake syntax](https://cmake.org/cmake/help/latest/index.html).
- Library file integration mode
  For third-party libraries running on HarmonyOS 5.0 or later, use the OHOS NDK for compilation. For details, please refer to [OHOS NDK Usage Guide](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/ndk-development-overview), which covers instructions for compiling CMake-built libraries, non-CMake-built libraries, and libraries with dependencies.
  After the game project is compiled, copy the compiled third-party library files to the corresponding directory of the game project.
  To help you improve the efficiency of adaptation to HarmonyOS 5.0 or later, the [HPKBUILD build script](https://gitee.com/han_jin_fei/lycium?_from=gitee_search), a C/C++ open-source library, is provided for HarmonyOS 5.0 or later to facilitate quick compilation, verification, and long-term maintenance. You can selectively use this open-source project. The **main** directory of this project contains the compilation scripts of each open-source third-party library that has been adapted to HarmonyOS 5.0 or later. Each open-source third-party library has its own compilation script directory, which contains the build description file (HPKBUILD) and the verification value (SHA512SUM) used to verify the official source package. Some third-party libraries have been patched due to platform differences. Therefore, some third-party library directories contain patch files. For details, please refer to the **libzip** directory.

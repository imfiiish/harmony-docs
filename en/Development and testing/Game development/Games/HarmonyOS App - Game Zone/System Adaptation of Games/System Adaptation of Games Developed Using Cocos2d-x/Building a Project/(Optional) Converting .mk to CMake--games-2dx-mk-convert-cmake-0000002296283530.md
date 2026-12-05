---
title: "(Optional) Converting .mk to CMake"
source: https://developer.huawei.com/consumer/en/doc/doccenter-games/games-2dx-mk-convert-cmake-0000002296283530
fileName: games-2dx-mk-convert-cmake-0000002296283530
lang: en
section: "Development and testing > Game development > Games > HarmonyOS App - Game Zone > System Adaptation of Games > System Adaptation of Games Developed Using Cocos2d-x > Building a Project"
updated: "2026-11-17 12:20:05"
---
# (Optional) Converting .mk to CMake

A project of HarmonyOS 5.0 or later is developed using DevEco Studio and built using Hvigor. The C++ part is built using CMake. If your game project has already been built using CMake, skip this section.

If your current Android project uses Android.mk for building, you need to generate a CMake build file for adaptation to HarmonyOS 5.0 and later versions. To reduce the workload, you can generate build files for HarmonyOS 5.0 and later versions based on the Android build logic. You can use the CMake **conversion tool** provided by us for building.

- The conversion tool does not support the following scenarios:
  - Custom function.
  - Multiple libraries declared in a single Android.mk file.
  - Library build statements such as include $(BUILD_STATIC_LIBRARY) are included in conditional commands.
- In addition to using the tool for conversion, you can also manually convert the files.

#### Conversion Using a Tool

#### Procedure

1. Download the MkConverter_jar.zip conversion tool and decompress the MkConverter.jar file in the package to the local PC.
2. Prepare the parameters required for running the tool.
  | Mode | Required Parameter |
  | --- | --- |
  | Single-file mode | Absolute path of the **Android.mk** file. |
  | Full-project mode | Absolute path of the **Application.mk** file.Absolute path of the parent directory (**NDK_MODULE_PATH**) of the module.Variables that are not defined in the **Application.mk** and **Android.mk** files but need to be used during compilation. |
3. In the CLI, go to the directory where the MkConverter.jar file is located and run the following command to run the tool:
  - For the single-file mode, run the following command:
    ```
    java -jar .\MkConverter.jar simple {Absolute path of the Android.mk file}
    ```
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/68/v3/qlypMmDpRUyA1w7GoCKMtg/en-us_image_0000002382054565.png?HW-CC-KV=V1&HW-CC-Date=20261205T130655Z&HW-CC-Expire=31536000000&HW-CC-Sign=A40D3CDDFADED9828BDEE6D9E7E0AAD2EDFF5E57BBCFBBF2AD274FD4A3CA7A61)
  - For the full-project mode, perform the following steps:
    1. Run the following command:
      ```
      java -jar .\MkConverter.jar project {Absolute path of the Application.mk file}
      ```
    2. Enter the absolute path of NDK_MODULE_PATH as prompted. Separate multiple absolute paths with spaces.
    3. To add global variables that are not defined in Application.mk and Android.mk, add them in the format of "key=value". If no global variable needs to be added, enter N to end the input.
    4. The CLI prompts you whether to automatically replace Android in the path and file name with HarmonyOS. If you enter Y, the following conversion will be automatically performed:
      - android/Android will be replaced by ohos.
      - ANDROID will be replaced by OHOS.
    5. Wait for the program to automatically execute and generate the corresponding CMakeLists.txt file in the same directory as Android.mk.
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4f/v3/bm99_pLLT7ShEny_ebLEaw/en-us_image_0000002348453856.png?HW-CC-KV=V1&HW-CC-Date=20261205T130655Z&HW-CC-Expire=31536000000&HW-CC-Sign=3296699A18B5ACF23F1114464EDBC819763FDA48399B0123C74C200A35ADDBEB)
4. Check logs.
  The program outputs **WARN** or **ERROR** information for unexpected situations, which need to be handled. You can quickly locate the error based on the error file and line number, rectify the error, and run the program again.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/24/v3/739ddDLUREaRc7e3FgSTuA/en-us_image_0000002382054569.png?HW-CC-KV=V1&HW-CC-Date=20261205T130655Z&HW-CC-Expire=31536000000&HW-CC-Sign=602F4B9A8D8B510326C06A5B119155827BC0027D36D72A1419310295D093A7DC)
  As shown in the red box in the preceding figure, the syntax in line 4 of the **Android.mk** file does not meet the expectation. The correct syntax should be **LOCAL_SRC_FILES :=\**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/80/v3/NAeObTsISM-GMbcppH2dfA/en-us_image_0000002382054573.png?HW-CC-KV=V1&HW-CC-Date=20261205T130655Z&HW-CC-Expire=31536000000&HW-CC-Sign=2D30AD294076F118D171EEAECF2B8C14F14FD565215EE11E1F61475D041A9A6C)
5. Open the newly generated CMakeLists.txt file and perform the following steps to modify it. If you have selected the option to automatically replace Android in the path and file name with HarmonyOS during tool execution, skip this step.
  - Change the Android source file name in the file to the source file name of HarmonyOS 5.0 or later. For example, change xxx-android.cpp to xxx-ohos.cpp.
    Ensure that *xxx***-ohos.cpp** exists in the project directory.
  - Check whether all HarmonyOS .cpp source files exist in CMakeLists.txt. If not, manually add them.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/87/v3/-afrQG1MRDWclC4_8X4yGw/en-us_image_0000002382174273.png?HW-CC-KV=V1&HW-CC-Date=20261205T130655Z&HW-CC-Expire=31536000000&HW-CC-Sign=518338D72DD12F272D1B3C5E4F363D73E099887F1FED3BAD3D8C588D52149DFD)

#### Conversion Example

Before conversion:

```
LOCAL_PATH := $(call my-dir)
include $(CLEAR_VARS)
LOCAL_MODULE := cpp_tests_shared
LOCAL_MODULE_FILENAME := libcpp_tests
LOCAL_ARM_MODE := arm
LOCAL_SRC_FILES := main.cpp \
../../../Classes/ActionManagerTest/ActionManagerTest.cpp \
../../../Classes/controller.cpp
LOCAL_C_INCLUDES := $(LOCAL_PATH)/../../../Classes \
                    $(LOCAL_PATH)/../../../../..
LOCAL_EXPORT_C_INCLUDES := $(LOCAL_PATH)/../../../include
LOCAL_STATIC_LIBRARIES := cc_static
include $(BUILD_SHARED_LIBRARY)
$(call import-module, cocos)
```

After conversion:

```
cmake_minimum_required(VERSION 3.6)
project(cpp_tests_shared)
set(src_files main.cpp
             ../../../Classes/ActionManagerTest/ActionManagerTest.cpp
             ./../../Classes/controller.cpp
             )
add_library(${PROJECT_NAME} SHARED ${src_files})
target_include_directories(${PROJECT_NAME} PRIVATE ${CMAKE_CURRENT_SOURCE_DIR}/../../../Classes
                                           PRIVATE ${CMAKE_CURRENT_SOURCE_DIR}/../../../../..
                                           )
target_include_directories(${PROJECT_NAME} PUBLIC ${CMAKE_CURRENT_SOURCE_DIR}/../../../include)
target_link_libraries(${PROJECT_NAME} PUBLIC cc_static)
add_subdirectory(${CMAKE_CURRENT_SOURCE_DIR}/../../../../../../../cocos cocos)
```

#### Manual Conversion

1. Create a CMakeList.txt file.
2. Declare the CMake version at the beginning of the file.
  ```
  cmake_minimum_required(VERSION 3.6)
  ```
  The specific version depends on the command used. Version 3.6 can generally meet the requirements.
3. Copy all statements in Android.mk to the CMakeList.txt file.
4. Replace the original syntax in Android.mk with the CMake syntax.
  - The statements in Application.mk can be added to the entry CMakeLists.txt file, that is, CMakeLists.txt corresponding to Android.mk in the jni directory of the Android project.
  - If there are statements that are not listed in the table, replace them with the corresponding CMake syntax.
  | Application.mk | CMake |
  | --- | --- |
  | APP_CFLAGS | add_compile_options |
  | APP_CONLYFLAGS | set(CMAKE_C_FLAGS "${CMAKE_C_FLAGS} xxx"} |
  | APP_CPPFLAGS | set(CMAKE_CXX_FLAGS "${CMAKE_CXX_FLAGS} xxx"} |
  | APP_CXXFLAGS | set(CMAKE_CXX_FLAGS "${CMAKE_CXX_FLAGS} xxx"} |
  | APP_LDFLAGS | add_link_options |
  | Android.mk | CMake |
  | --- | --- |
  | include $(BUILD_EXECUTABLE) | add_executable (used together with LOCAL_MODULE) |
  | include $(BUILD_SHARED_LIBRARY) | add_library (used together with LOCAL_MODULE) |
  | include $(BUILD_STATIC_LIBRARY) | add_library (used together with LOCAL_MODULE) |
  | include $(PREBUILT_STATIC_LIBRARY) | add_library(xxx STATIC IMPORTED GLOBAL) |
  | LOCAL_MODULE | project (used together with add_executable/add_library after being defined) |
  | LOCAL_SRC_FILES | Common build: source file list of add_executable or add_library, which can be carried by custom variables Prebuild: set_target_properties(xxx PROPERTIES IMPORTED_LOCATION "${path}/libxxx.a") |
  | LOCAL_CPP_FEATURES | target_compile_features |
  | LOCAL_C_INCLUDES | target_include_directories |
  | LOCAL_EXPORT_C_INCLUDES | Common build: target_include_directories Prebuild: set_target_properties(xxx PROPERTIES INTERFACE_INCLUDE_DIRECTORIES "${path}/include") |
  | LOCAL_CFLAGS | target_compile_options |
  | LOCAL_CPPFLAGS | target_compile_options |
  | LOCAL_STATIC_LIBRARIES | target_link_libraries |
  | LOCAL_SHARED_LIBRARIES | target_link_libraries |
  | LOCAL_WHOLE_STATIC_LIBRARIES | target_link_libraries |
  | LOCAL_LDLIBS | target_link_libraries |
  | LOCAL_LDFLAGS | target_link_options |
  | LOCAL_ARM_MODE | target_compile_options |
  | LOCAL_ARM_NEON | target_compile_options |
  | $(call import-module,xxx) | add_subdirectory (Convert the path to a relative path based on ndk_module_path.) |
5. Perform the preceding conversion for all Android.mk files and place the CMakeLists.txt file in the same directory as the Android.mk file.

---
title: "mk转换CMake（可选）"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-2dx-mk-convert-cmake-0000002296283530
fileName: games-2dx-mk-convert-cmake-0000002296283530
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > HarmonyOS APP游戏专区 > 游戏的系统适配 > Cocos2d-x引擎游戏的系统适配 > 构建发布工程"
updated: "2026-10-26 08:58:41"
---
# mk转换CMake（可选）

HarmonyOS 5.0及以上工程使用Deveco Studio进行开发，以Hvigor作为构建工具，其C++部分通过CMake构建。如果当前游戏工程已经使用CMake构建，可跳过本章节。

如果游戏当前的Android工程使用Android.mk构建，在进行HarmonyOS 5.0及以上的系统的适配时需要自行生成CMake构建文件。为了减少工作量，可以基于Android的构建逻辑生成HarmonyOS 5.0及以上的构建文件。您可以使用我们提供的CMake**转换工具**进行构建。

- 转换工具暂不支持如下场景：
  - 自定义函数。
  - 单个Android.mk文件中声明多个库。
  - include $(BUILD_STATIC_LIBRARY)等库构建语句包含在条件命令中。
- 除了使用工具进行转换，你还可以通过手动方式转换。

#### 使用工具转换

#### 转换步骤

1. 下载MkConverter_jar.zip转换工具，并将软件包中的MkConverter.jar文件解压到本地。
2. 准备工具运行所需参数。
  | 模式 | 需要准备的参数 |
  | --- | --- |
  | 单文件模式 | Android.mk文件的绝对路径。 |
  | 全工程模式 | Application.mk文件的绝对路径。Module父目录（NDK_MODULE_PATH）的绝对路径。未在Application.mk及Android.mk中定义，但编译过程中需要使用到的变量。 |
3. 在命令行窗口进入MkConverter.jar所在路径，执行如下命令运行工具。
  - 单文件模式。执行如下命令行：
    ```
    java -jar .\MkConverter.jar simple {Android.mk文件的绝对路径}
    ```
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6f/v3/X5xBNYiLRoGOSjOvoXkz8w/zh-cn_image_0000002382054565.png?HW-CC-KV=V1&HW-CC-Date=20261205T121333Z&HW-CC-Expire=31536000000&HW-CC-Sign=E560D414D3795E9B9FDB6FF86519D7402EBF27389B5EB06806681C97B40B92C6)
  - 全工程模式操作步骤如下：
    1. 执行如下命令行：
      ```
      java -jar .\MkConverter.jar project {Application.mk文件的绝对路径}
      ```
    2. 按照提示输入NDK_MODULE_PATH的绝对路径，多个绝对路径需以空格分割。
    3. 若需添加Application.mk和Android.mk中未定义的全局变量，请按“key=value”的格式添加。若无需添加，请输入“N”结束输入。
    4. 命令行窗口提示是否将路径和文件名中Android字样自动替换为HarmonyOS，若输入“Y”，将自动进行以下转换：
      - android/Android将替换为ohos
      - ANDROID将替换为OHOS
    5. 等待程序自动执行，并在Android.mk的同级目录生成相应的CMakeLists.txt。
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6f/v3/gNYJLNxiQ3WrrfL1qNiOlw/zh-cn_image_0000002348453856.png?HW-CC-KV=V1&HW-CC-Date=20261205T121333Z&HW-CC-Expire=31536000000&HW-CC-Sign=DB78C93C89BDE59A3EF718CAA82DF402F804C027A2E3B74484D729409F1DF1B2)
4. 日志检查处理。
  程序对不符合预期的情况会输出WARN或ERROR信息，需要处理，可根据报错文件及行号，快速找到错误位置，修正后重新执行。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3f/v3/N20sGQHcTrWdEfKWnoNedg/zh-cn_image_0000002382054569.png?HW-CC-KV=V1&HW-CC-Date=20261205T121333Z&HW-CC-Expire=31536000000&HW-CC-Sign=86EAA343C3D5ED1805CF96F83132B4497FD274EA6D88F7F8B8419F0BAD6910FD)
  如上图红框中的“WARN”提示，表示Android.mk中第4行的语法不符合预期，正确应是“LOCAL_SRC_FILES :=\”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/80/v3/NkdK7lU_Tne5j9KTMFnwNg/zh-cn_image_0000002382054573.png?HW-CC-KV=V1&HW-CC-Date=20261205T121333Z&HW-CC-Expire=31536000000&HW-CC-Sign=4070856831D8D65E9C7740E9BB82E4E33B40239882A1184D18B19E799E64BAC5)
5. 打开新生成的CMakeLists.txt文件，根据如下步骤进行修改。若工具执行时已选择自动将路径和文件名中Android字样替换为HarmonyOS，请跳过本步骤。
  - 将文件中的Android源文件名修改为HarmonyOS 5.0及以上的源文件名，如“xxx-android.cpp”修改为“xxx-ohos.cpp”。
    修改时请确认“xxx-**ohos**.cpp”在工程目录中存在。
  - 检查所有HarmonyOS cpp源文件在CMakeLists.txt中是否都已经存在，如不存在则需要手动添加。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/66/v3/Okfa0eBPS3igItYJxZJuBg/zh-cn_image_0000002382174273.png?HW-CC-KV=V1&HW-CC-Date=20261205T121333Z&HW-CC-Expire=31536000000&HW-CC-Sign=47F62EAA2C765CDAD8725E5D803F1C7F938152EB250F6D31A1FBC07FE3DBF7DC)

#### 转换样例

转换前：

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

转换后：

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

#### 手动转换

1. 创建一个新的CMakeList.txt文件。
2. 在文件起始位置声明cmake版本。
  ```
  cmake_minimum_required(VERSION 3.6)
  ```
  具体版本与使用命令有关，3.6版本基本可满足需求。
3. 将Android.mk中的语句全部复制到CMakeList.txt文件中。
4. 将原有Android.mk中的原有语法替换为CMake语法。
  - Application.mk中的语句，可添加在入口CMakeLists.txt中，即Android工程jni目录下的Android.mk对应的CMakeLists.txt。
  - 如有表格中未列出的语句，请自行替换为对应的CMake语法。
  | Application.mk | CMake |
  | --- | --- |
  | APP_CFLAGS | add_compile_options |
  | APP_CONLYFLAGS | set(CMAKE_C_FLAGS "${CMAKE_C_FLAGS} xxx"} |
  | APP_CPPFLAGS | set(CMAKE_CXX_FLAGS "${CMAKE_CXX_FLAGS} xxx"} |
  | APP_CXXFLAGS | set(CMAKE_CXX_FLAGS "${CMAKE_CXX_FLAGS} xxx"} |
  | APP_LDFLAGS | add_link_options |
  | Android.mk | CMake |
  | --- | --- |
  | include $(BUILD_EXECUTABLE) | add_executable（与LOCAL_MODULE结合使用） |
  | include $(BUILD_SHARED_LIBRARY) | add_library（与LOCAL_MODULE结合使用） |
  | include $(BUILD_STATIC_LIBRARY) | add_library（与LOCAL_MODULE结合使用） |
  | include $(PREBUILT_STATIC_LIBRARY) | add_library(xxx STATIC IMPORTED GLOBAL) |
  | LOCAL_MODULE | project（定义后，与add_executable/add_library结合使用） |
  | LOCAL_SRC_FILES | 普通构建：add_executable 或 add_library的源文件列表，可使用自定义变量承载 预构建：set_target_properties(xxx PROPERTIES IMPORTED_LOCATION "${path}/libxxx.a" ) |
  | LOCAL_CPP_FEATURES | target_compile_features |
  | LOCAL_C_INCLUDES | target_include_directories |
  | LOCAL_EXPORT_C_INCLUDES | 普通构建：target_include_directories 预构建：set_target_properties(xxx PROPERTIES INTERFACE_INCLUDE_DIRECTORIES "${path}/include") |
  | LOCAL_CFLAGS | target_compile_options |
  | LOCAL_CPPFLAGS | target_compile_options |
  | LOCAL_STATIC_LIBRARIES | target_link_libraries |
  | LOCAL_SHARED_LIBRARIES | target_link_libraries |
  | LOCAL_WHOLE_STATIC_LIBRARIES | target_link_libraries |
  | LOCAL_LDLIBS | target_link_libraries |
  | LOCAL_LDFLAGS | target_link_options |
  | LOCAL_ARM_MODE | target_compile_options |
  | LOCAL_ARM_NEON | target_compile_options |
  | $(call import-module,xxx) | add_subdirectory (需要根据ndk_module_path转化为相对路径） |
5. 对所有Android.mk做如上转换，CMakeLists.txt放在Android.mk同级目录即可。

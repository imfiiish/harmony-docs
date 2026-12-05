---
title: "Building an NDK Project with Prebuilt Libraries"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/build-with-ndk-prebuilts
fileName: build-with-ndk-prebuilts
lang: en
section: "Guides and API references > Guides > NDK Development > Building an NDK Project"
updated: "2026-12-02 11:46:54"
---
# Building an NDK Project with Prebuilt Libraries

In an NDK project, you can use the CMake syntax to import and use prebuilt libraries. When prebuilt libraries are referenced, both those in the module's **libs** directory and those declared in the **CMakeLists.txt** build script are packaged.

#### Constraints for Using Prebuilt Libraries

1. Ensure that the imported .so dynamic libraries are compiled using the [HarmonyOS NDK build toolchain](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/build-with-ndk-overview). For details about how to compile prebuilt libraries using the [HarmonyOS NDK build toolchain](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/build-with-ndk-overview), see [Using CMake to Configure the HarmonyOS Build Toolchain](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/toolchain-cmake-build-project#cmake-third-party-library-adaptation-process).
2. Ensure that dependencies of the imported .so dynamic libraries are also imported into the project and compiled using the [HarmonyOS NDK toolchain](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/build-with-ndk-overview).

#### Importing a Prebuilt Library

You can use a prebuilt library by directly copying the prebuilt library files to your project directory. For example, if you need to use the prebuilt library libavcodec_ffmpeg.so in your project, the development-time storage path is as shown in the following figure:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e3/v3/OQiWD1EyQ2y7gfpAs2m6Lg/en-us_image_0000002828670589.png?HW-CC-KV=V1&HW-CC-Date=20261205T130510Z&HW-CC-Expire=31536000000&HW-CC-Sign=FCA686F14D948687A5AF23645B4AAF5B6A6693CAF18FB3952F97C93012ED79A8)

To use it in your project, add it through **add_library** in the module's **CMakeLists.txt** build script and declare information such as the path to the prebuilt library. Then you can declare the link to the prebuilt library in **target_link_libraries**. The following is an example of the build script:

```
add_library(library SHARED hello.cpp)

add_library(avcodec_ffmpeg SHARED IMPORTED)
set_target_properties(avcodec_ffmpeg
    PROPERTIES
    IMPORTED_LOCATION ${CMAKE_CURRENT_SOURCE_DIR}/third_party/FFmpeg/libs/${OHOS_ARCH}/libavcodec_ffmpeg.so)

target_link_libraries(library PUBLIC libace_napi.z.so avcodec_ffmpeg)
```

Add **include_directories** in the module's **CMakeLists.txt** build script.

```
include_directories(
    # ...
    ${CMAKE_CURRENT_SOURCE_DIR}/third_party/FFmpeg/include
)
```

When prebuilt libraries are used in the HAR, the currently built libraries and prebuilt libraries required for linking are packed to the **libs** directory in the HAR, as shown in the following figure.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5d/v3/Wo8pQtYgT3SMM5gL_EzzqA/en-us_image_0000002800270702.png?HW-CC-KV=V1&HW-CC-Date=20261205T130510Z&HW-CC-Expire=31536000000&HW-CC-Sign=5E0D0437B5083E42B2A5BB166E0DD62F6772E00FA4A8C72861DD9682CA5B689E)

#### Resolving the SONAME Issue with Prebuilt Libraries

Ensure that the imported prebuilt dynamic libraries (.so files) have the correct SONAME set.

If a prebuilt .so file lacks a SONAME, the linker will embed the absolute path of the .so file into the **dynamic section** of dependent binaries. When these binaries are packaged into a HAP for release, the dynamic loader may fail to locate the .so file, leading to runtime errors.

Use the **llvm-readelf** tool to verify whether a .so file has a SONAME set. The tool's path depends on your installation: **${DevEco Studio installation directory}/sdk/default/HarmonyOS/native/llvm/bin** or **${command-line-tools installation directory}/sdk/default/HarmonyOS/native/llvm/bin/llvm-readelf**.

Example:

```
> ${YOUR_PATH}/command-line-tools/sdk/default/HarmonyOS/native/llvm/bin/llvm-readelf -d libavcodec_ffmpeg.so | grep SONAME
0x000000000000000e (SONAME)             Library soname: [libavcodec_ffmpeg.so]
```

For prebuilt dynamic libraries (.so files) built with CMake, no additional configuration is required for setting the SONAME, since CMake automatically sets the SONAME for them as long as the target platform supports it.

For prebuilt dynamic libraries (.so files) built with other tools, explicitly configure **ldflags** to set the SONAME.

```
${...}/clang++ ${...} -Wl,-soname,libavcodec_ffmpeg.so
```

#### Using a Prebuilt Library Integrated in a Remote HAR Dependency

To use a prebuilt library integrated in a remote dependency HAR, write the reference script in **CMakeLists.txt** as follows:

```
set(DEPENDENCY_PATH ${CMAKE_CURRENT_SOURCE_DIR}/../../../oh_modules)
add_library(library SHARED IMPORTED)
set_target_properties(library
    PROPERTIES
    IMPORTED_LOCATION ${DEPENDENCY_PATH}/library/libs/${OHOS_ARCH}/liblibrary.so)
add_library(entry SHARED hello.cpp)
target_link_libraries(entry PUBLIC libace_napi.z.so library)
```

#### Using a Prebuilt Library Integrated in a Local HAR

To use a prebuilt library integrated in a local HAR, write the reference script in **CMakeLists.txt** as follows:

```
set(LIBRARY_DIR "${NATIVERENDER_ROOT_PATH}/../../../../library/build/default/intermediates/libs/default/${OHOS_ARCH}/")
add_library(library SHARED IMPORTED)
set_target_properties(library
    PROPERTIES
    IMPORTED_LOCATION ${LIBRARY_DIR}/liblibrary.so)
add_library(entry SHARED hello.cpp)
target_link_libraries(entry PUBLIC libace_napi.z.so library)
```

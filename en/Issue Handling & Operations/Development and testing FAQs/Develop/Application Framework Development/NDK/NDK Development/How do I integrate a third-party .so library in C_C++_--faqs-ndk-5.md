---
title: "How do I integrate a third-party .so library in C/C++?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-ndk-5
fileName: faqs-ndk-5
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > NDK > NDK Development"
updated: "2026-05-15 01:46:49"
---
# How do I integrate a third-party .so library in C/C++?

The development process is as follows:

1. Build the .so library.
  For details, see:
  [Building an NDK Project with CMake](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/build-with-ndk-cmake)
2. Integrate the .so library.
  - Method 1: Directly integrate the library in C/C++.
  - Method 2: Use dlopen to integrate the library in C/C++.

Sample code:

1. Build the .so library.
  ```
  // sub.h 
  extern "C" {
  double sub(double a, double b); 
  }
  ```
  ```
  // sub.cpp 
  #include <iostream> 
  #include "sub.h" 
  double sub(double a, double b) 
  { 
      return a - b; 
  }
  ```
  ```
  # CMakeLists.txt
  cmake_minimum_required(VERSION 3.4.1)
  project(libSub)
  # Compile source code 
  add_library(nativeSub SHARED sub.cpp)
  ```
2. Integrate the .so library.
  - Directly integrate the library in C/C++.
    Place the generated .so library in the **entry/libs** directory of your project, and place the corresponding header file in the **cpp** directory. Modify the **CMakeLists.txt** file and add the .so library to the project for build and reference. Then, include the header file to the native side.
    ```
    # CMakeLists.txt
    # the minimum version of CMake.
    cmake_minimum_required(VERSION 3.5.0)
    project(ndk1)
    
    set(NATIVERENDER_ROOT_PATH ${CMAKE_CURRENT_SOURCE_DIR})
    
    if(DEFINED PACKAGE_FIND_FILE)
        include(${PACKAGE_FIND_FILE})
    endif()
    
    include_directories(${NATIVERENDER_ROOT_PATH}
                        ${NATIVERENDER_ROOT_PATH}/include)
    
    add_library(entry SHARED napi_init.cpp)
    target_link_libraries(entry PUBLIC libace_napi.z.so  libhilog_ndk.z.so)
    target_link_libraries(entry PUBLIC ${NATIVERENDER_ROOT_PATH}/../../../libs/arm64-v8a/libnativeSub.so)
    ```
    ```
    #include "sub.h"
    
    static napi_value Sub(napi_env env, napi_callback_info info)
    {
        size_t requireArgc = 2;
        size_t argc = 2;
        napi_value args[2] = {nullptr};
        napi_get_cb_info(env, info, &argc, args , nullptr, nullptr);
        napi_valuetype valuetype0;
        napi_typeof(env, args[0], &valuetype0);
        napi_valuetype valuetype1;
        napi_typeof(env, args[1], &valuetype1);
        double value0;
        napi_get_value_double(env, args[0], &value0);
        double value1;
        napi_get_value_double(env, args[1], &value1);
        napi_value sum;
        napi_create_double(env, sub(value0, value1), &sum);
        return sum;
    }
    ```
  - Use dlopen to integrate the library in C/C++.
    Place the .so library in the **entry/libs** directory, pass the sandbox path from ArkTS to native, and call **dlopen** to load the library. Note that the source code of the .so library referenced in this mode must be enclosed in extern "C" {} during compilation. That is, the functions must be compiled in C compilation mode.
    ```
    import { hilog } from '@kit.PerformanceAnalysisKit';
    import testNapi from 'libentry.so';
    
    @Entry
    @Component
    struct Index {
      @State message: string = 'Hello World';
    
      build() {
        Row() {
          Column() {
            Text(this.message)
              .fontSize(50)
              .fontWeight(FontWeight.Bold)
              .onClick(() => {
                let path = this.getUIContext().getHostContext()!.bundleCodeDir; // Get project path
                hilog.info(0x0000, 'testTag', 'Test NAPI 2 + 3 = %{public}d', testNapi.subSobyDlOpenSo(2, 3, path + '/libs/arm64/libnativeSub.so')); // Transfer parameter path information to the native side
              })
          }
          .width('100%')
        }
        .height('100%')
      }
    }
    ```
    ```
    #include <dlfcn.h>
    typedef double (*Sub)(double, double);
    static napi_value SubSobyDlOpenSo(napi_env env, napi_callback_info info) {
        size_t requireArgc = 3;
        size_t argc = 3;
        napi_value args[3] = {nullptr};
        napi_get_cb_info(env, info, &argc, args, nullptr, nullptr);
        double value0;
        napi_get_value_double(env, args[0], &value0);    
        double value1;
        napi_get_value_double(env, args[1], &value1);
        char* path = new char[1024];
        size_t size = 1024;
        napi_get_value_string_utf8(env, args[2], path, 255, &size); // Obtain dynamic library path information
        void *handle = dlopen(path, RTLD_LAZY);                     // Open the dynamic link library with path as path
        napi_value result;
        Sub sub_func = (Sub)dlsym(handle, "sub");                   // Get the function named sub
        napi_create_double(env, sub_func(value0, value1), &result);
        dlclose(handle);                                            // Finally, close the dynamic library
        return result;
    }
    ```

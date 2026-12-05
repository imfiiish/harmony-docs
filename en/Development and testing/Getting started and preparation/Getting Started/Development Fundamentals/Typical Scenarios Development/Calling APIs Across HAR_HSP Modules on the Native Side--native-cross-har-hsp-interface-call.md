---
title: "Calling APIs Across HAR/HSP Modules on the Native Side"
source: https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/native-cross-har-hsp-interface-call
fileName: native-cross-har-hsp-interface-call
lang: en
section: "Development and testing > Getting started and preparation > Getting Started > Development Fundamentals > Typical Scenarios Development"
updated: "2026-12-02 11:47:04"
---
# Calling APIs Across HAR/HSP Modules on the Native Side

#### Overview

In large-scale app development, an app is usually divided into multiple service modules, which provide SDK capabilities in the form of HSP or HAR packages. Normally, native APIs are provided for calling the SDK capabilities from HAP modules to implement complex functionalities of the app. One common challenge is making interface calls across HAR/HSP modules on the native side. This topic dives into two typical scenarios for cross-module calls on the native side:

#### How to Implement

As shown in Figure 1, the process of calling APIs across HAR/HSP modules on the native side involves the following steps:

1. In Module 1 (HAP), the ArkTS side calls native APIs using Node-API.
2. The native side of Module 1 (HAP) calls native APIs of Module 2 (HSP/HAR) as follows:
  1. In the called module, create a header file in Module2 (HSP/HAR), and configure the header file for export in build-profile.json5.
  2. In the CMakeLists.txt file of Module2 (HSP/HAR), configure the source files to be included in the .so file.
  3. In the oh-package.json5 file of the calling module, configure Module2 (HSP/HAR) as a dependency of Module1 (HAP).
  4. In the CMakeLists.txt file of Module1 (HAP), configure the .so file of Module2 for inclusion.
  5. After importing the header file of Module2 (HSP/HAR), the calling module can call the Native methods provided by Module2 (HSP/HAR).
3. In Module 2 (HSP/HAR), the native side uses Node-API to load the module and call ArkTS APIs.

**Figure 1** Cross-HAR/HSP module calling on the Native side

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/57/v3/rKuOShEXRay2e8CRxl_QUA/en-us_image_0000002800108620.png?HW-CC-KV=V1&HW-CC-Date=20261205T130646Z&HW-CC-Expire=31536000000&HW-CC-Sign=FF4D6301255626B15BE2D037DE50ADC668291FB4362F5CCB11E0E3DB1D50B115)

#### Native-to-Native Calls Across HAR/HSP Modules

As shown in the following figure, the process of native-to-native call across HAR/HSP modules is Module 1 ArkTS -> Module 1 native -> Module 2 native. In a HarmonyOS project, the native-to-native calls across HAR/HSP modules are actually the calls in C++. You only need to configure the compilation dependencies. The key to implementing the native method call across HAR/HSP modules on the native side is to configure header file export in the build-profile.json5 file of Module2 (HSP/HAR) and configure the source file in the CMakeLists.txt file to the .so file.

**Figure 2** Native-to-Native calls across HAR/HSP modules

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b8/v3/Gl0oKRXfRDqKQave0da_eg/en-us_image_0000002828548515.png?HW-CC-KV=V1&HW-CC-Date=20261205T130646Z&HW-CC-Expire=31536000000&HW-CC-Sign=E78ABFD0133F300A5BA943E2DF602424BE5A4A7E8428711500D1ED9387C6DD59)

#### Development Process

To implement native-to-native calls across HAR/HSP modules, you need to implement ArkTS-to-native calls in Module 1 (HAP) and native-to-native calls from Module 1 (HAP) to Module 2 (HSP/HAR). In this scenario, the cross-module call procedure is the same for the HAR and HSP modules. The following uses the HAR module as an example.

1. You need to create the staticModule module of Module2 (HAR). For details, see [Creating a HAR Module](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-har#section643521083015).
2. In Module2, create the C++ file napi_har.cpp, create its header file napi_har.h, and define the native method.
  The napi_har.cpp code is as follows:
  ```
  #include "napi/native_api.h"
  #include "napi_har.h"
  
  double harNativeAdd(double a, double b) {
      return a + b;
  }
  ```
  The napi_har.h code is as follows:
  ```
  #ifndef CROSSMODULEREFERENCE_NAPI_HAR_H
  #define CROSSMODULEREFERENCE_NAPI_HAR_H
  #include <js_native_api_types.h>
  // ...
  double harNativeAdd(double a, double b);
  napi_value harArkTSAdd(double a, double b);
  #endif
  ```
3. Expose the header file in **build-profile.json5** of Module 2. If **headerPath** is not configured, Module 1 cannot reference the header file of Module 2.
  ```
  {
    "apiType": "stageMode",
    "buildOption": {
      "externalNativeOptions": {
        "path": "./src/main/cpp/CMakeLists.txt",
        "arguments": "",
        "cppFlags": "",
        "abiFilters": ["x86_64", "arm64-v8a"]
      },
      "nativeLib": {
        "headerPath": "./src/main/cpp"
      },
      // ...
  }
  ```
4. In the **CMakeLists.txt** file of Module 2, add the source file to the .so package.
  ```
  # staticModule\src\main\cpp\CMakeLists.txt
  add_library(add SHARED napi_init.cpp napi_har.cpp)
  ```
5. In the **oh-package.json5** file of Module 1, configure the dependency on Module 2. In this example, **staticModule** is the file name of the newly created HAR module, and **static_module** is the name of the HAR module.
  ```
  {
    "name": "entry",
    "version": "1.0.0",
    "description": "Please describe the basic information.",
    "main": "",
    "author": "",
    "license": "",
    "dependencies": {
      "libentry.so": "file:./src/main/cpp/types/libentry",
      "static_module": "file:../staticModule",
      // ...
    }
  }
  ```
6. Configure the SO dependency in the **CMakeLists.txt** file of Module 1.
  In static_module::add, the first parameter static_module is the name of module 2, and the second parameter add is the name of the SO file compiled by module 2 (the lib prefix is not required). By default, the module name of Module 2 is the same as the .so file name. In this example, the .so file name is **add**.
  ```
  # entry\src\main\cpp\CMakeLists.txt
  target_link_libraries(entry PUBLIC libace_napi.z.so static_module::add shared_module::calc)
  ```
7. Import the header file napi_har.h of Module2 to napi_init.cpp of Module1 and call the native method harNativeAdd().
8. Call **invokeHarNative()** of Module 2 on the native side of Module 1.
  ```
  static napi_value invokeHarNative(napi_env env, napi_callback_info info)
  {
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
  
      napi_create_double(env, harNativeAdd(value0, value1), &sum);
  
      return sum;
  }
  ```
9. Call the native **invokeHarNative()** method on the ArkTS side of Module 1.
  ```
  Button($r('app.string.call_har_native_method'))
    .fontSize(16)
    .width('100%')
    .margin({ top: 12 })
    .onClick(() => {
      this.getUIContext().getPromptAction().showToast({
        message: 'HarNative method call succeed, result is ' + napi.invokeHarNative(2, 3).toString()
      });
    })
  ```

#### Native-to-ArkTS Calls Across HAR/HSP Modules

As shown in the following figure, the native-to-ArkTS calls across HAR/HSP modules are calls of ArkTS APIs based on [Native-to-Native Calls Across HAR/HSP Modules](#native-to-native-calls-across-harhsp-modules). The key is to obtain the **napi_env** of Module 1 in Module 2, load the module based on the **napi_env** value, and call ArkTS methods.

**Figure 4** Native-to-ArkTS calls across HAR/HSP modules

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ff/v3/nf4W1HrQRIyKsuRfQ49-og/en-us_image_0000002828668441.png?HW-CC-KV=V1&HW-CC-Date=20261205T130646Z&HW-CC-Expire=31536000000&HW-CC-Sign=664A877D897DE6A38E7F489CDBCB83C31ABAA842CA2A646C3EAC38706FDEAEAC)

#### How to Develop

The following walks you through on how to implement native-to-ArkTS calls across HAR/HSP modules.

1. After implementing [calling a native method across HAR/HSP modules on the native side](#native-to-native-calls-across-harhsp-modules), add the invokeHarArkTS() method to Module1 to prepare for calling the ArkTS method of the HAR module.
2. Add the native **setHarEnv()** method (used to pass **napi_env**) to Module 2, and add it to the header file.
  The napi_har.h code is as follows:
  ```
  #ifndef CROSSMODULEREFERENCE_NAPI_HAR_H
  #define CROSSMODULEREFERENCE_NAPI_HAR_H
  #include <js_native_api_types.h>
  napi_env g_main_env;
  void setHarEnv(napi_env env);
  double harNativeAdd(double a, double b);
  napi_value harArkTSAdd(double a, double b);
  #endif
  ```
  The napi_har.cpp code is as follows:
  ```
  void setHarEnv(napi_env env) {
      g_main_env = env;
  }
  ```
3. In the Init() method of napi_init.cpp in Module1, call the setHarEnv() method to pass napi_env in Module1 to Module2.
  ```
  EXTERN_C_START
  static napi_value Init(napi_env env, napi_value exports)
  {
      napi_property_descriptor desc[] = {
          { "add", nullptr, Add, nullptr, nullptr, nullptr, napi_default, nullptr },
          { "invokeHarNative", nullptr, invokeHarNative, nullptr, nullptr, nullptr, napi_default, nullptr },
          { "invokeHarArkTS", nullptr, invokeHarArkTS, nullptr, nullptr, nullptr, napi_default, nullptr },
          { "invokeHspNative", nullptr, invokeHspNative, nullptr, nullptr, nullptr, napi_default, nullptr },
          { "invokeHspArkTS", nullptr, invokeHspArkTS, nullptr, nullptr, nullptr, napi_default, nullptr }
      };
      napi_define_properties(env, exports, sizeof(desc) / sizeof(desc[0]), desc);
      setHarEnv(env);
       // ...
      return exports;
  }
  EXTERN_C_END
  ```
4. Create an ArkTS method in Module 2 and expose it to the native side of Module 2.
  ```
  export function add(a: number, b: number): number {
    return a + b;
  }
  ```
5. Configure the **build-profile.json5** file of Module 2 as follows:
  ```
  {
    "apiType": "stageMode",
    "buildOption": {
      // ...
      "arkOptions" : {
        "runtimeOnly" : {
          "sources": [
            "./src/main/ets/utils/Util.ets"
          ]
        }
      }
    },
    // ...
  }
  ```
6. Call the ArkTS method on the native side of Module2 and configure it in the header file. The detailed procedure is as follows:
  1. Use napi_load_module_with_info() to load the module. The second parameter is the path of the .ets file to be loaded, and the third parameter is the bundle name plus the module name.
  2. Use napi_get_named_property() to obtain the add() method exported by the module.
  3. Use napi_call_function() to call the add() method.
  The code of napi_har.cpp is as follows:
  ```
  napi_value harArkTSAdd(double a, double b) {
      napi_env env = g_main_env;
      napi_value module;
      napi_status status = napi_load_module_with_info(env, "static_module/src/main/ets/utils/Util", "com.example.crossmodulereference/entry", &module);
      if (napi_ok != status) {
          return 0;
      }
      
      napi_value addFunc;
      napi_get_named_property(env, module, "add", &addFunc);
      
      napi_value addResult;
      napi_value argv[2] = {nullptr, nullptr};
      napi_create_double(env, a, &argv[0]);
      napi_create_double(env, b, &argv[1]);
      napi_call_function(env, module, addFunc, 2, argv, &addResult);
      
      return addResult;
  }
  ```
7. Call **harArkTSAdd()** of Module 2 from the native side of Module 1.
  ```
  static napi_value invokeHarArkTS(napi_env env, napi_callback_info info)
  {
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
      
      return harArkTSAdd(value0, value1);
  }
  ```
8. Call the native **invokeHarArkTS()** method on the ArkTS side of Module 1.
  ```
  Button($r('app.string.call_har_ArkTS_method'))
    .fontSize(16)
    .width('100%')
    .margin({ top: 12 })
    .onClick(() => {
      this.getUIContext().getPromptAction().showToast({ message: 'HarArkTS method call succeed, result is '
        + napi.invokeHarArkTS(2, 3).toString() });
    })
  ```

#### Sample Code

- Calling APIs Across HAR and HSP Modules on the Native Side

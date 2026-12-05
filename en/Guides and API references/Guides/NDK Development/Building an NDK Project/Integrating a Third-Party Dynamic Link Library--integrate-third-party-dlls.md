---
title: "Integrating a Third-Party Dynamic Link Library"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/integrate-third-party-dlls
fileName: integrate-third-party-dlls
lang: en
section: "Guides and API references > Guides > NDK Development > Building an NDK Project"
updated: "2026-12-02 11:46:55"
---
# Integrating a Third-Party Dynamic Link Library

#### Overview

In actual development, the service features of a project may be provided by different teams. For example, team A develops certain features and builds them into a shared object (.so) library, and team B uses the .so library for subsequent development. The .so library can modularize project features, enhancing both code reusability and overall project maintainability. During application development, you may need to:

1. Import an .so library on the native side.
2. Import an .so library on the ArkTS side.

The following dives into the implementations in detail.

#### Importing a Third-Party .so Library on the Native Side

The process of importing a third-party .so library on the native side involves the following two parts:

Develop functions and compile them to create an .so library. For details, see [Building an NDK Project with CMake](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/build-with-ndk-cmake).

Reference an .so library on the native side to call its functions. You can use either of the following two ways:

- Build a dynamic link library.
- Use dlopen() to reference the .so library.

#### Building a Dynamic Link Library

**How to implement**

Add the .so library to the project, use CMake to build a dynamic link library on the native side, and include the head file to call its functions.

**How to develop**

The following walks you through on how to reference an .so library used for addition calculations.

1. Place the .so library file in the **entry/libs** directory of the related architecture, and place the corresponding header file in the **src/main/cpp** directory.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/15/v3/kzNjkysQQ--7fWwdwfEz1g/en-us_image_0000002800270704.png?HW-CC-KV=V1&HW-CC-Date=20261205T130510Z&HW-CC-Expire=31536000000&HW-CC-Sign=3A1CD99E51B7C2889F3DFB1F18C6FB6EFD7DB20B2E59DC089C33A8781F4231CB)
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6d/v3/YcfgdXOCRS-O4v5itD8n6Q/en-us_image_0000002800110768.png?HW-CC-KV=V1&HW-CC-Date=20261205T130510Z&HW-CC-Expire=31536000000&HW-CC-Sign=ACC4435D17343AE0C8DD49FAAA14599D9C251160D9F062D7EF78ADDE76C3275D)
2. Modify the **CMakeLists.txt** file in the **src/main/cpp** directory and use the **target_link_libraries** command to add the .so library to be preloaded to the project.
  ```
  # Compile and link third-party SO libraries
  target_link_libraries(entry PUBLIC ${NATIVERENDER_ROOT_PATH}/../../../libs/${OHOS_ARCH}/libnativeAdd.so)
  ```
3. Include the header file of the .so library on the native side.
  ```
  static napi_value NAPI_Global_nativeAdd(napi_env env, napi_callback_info info) {
      size_t argc = 2;
      napi_value args[2] = {nullptr};
  
      napi_get_cb_info(env, info, &argc, args, nullptr, nullptr);
  
      napi_valuetype valuetype0;
      napi_typeof(env, args[0], &valuetype0);
  
      napi_valuetype valuetype1;
      napi_typeof(env, args[1], &valuetype1);
  
      double value0;
      napi_get_value_double(env, args[0], &value0);
  
      double value1;
      napi_get_value_double(env, args[1], &value1);
  
      napi_value ret;
      napi_create_double(env, add(value0, value1), &ret);
  
      return ret;
  }
  
  // ...
  
  EXTERN_C_START
  static napi_value Init(napi_env env, napi_value exports) {
      napi_property_descriptor desc[] = {
          {"nativeAdd", nullptr, NAPI_Global_nativeAdd, nullptr, nullptr, nullptr, napi_default, nullptr},
          // ...
      napi_define_properties(env, exports, sizeof(desc) / sizeof(desc[0]), desc);
      return exports;
  }
  EXTERN_C_END
  ```
4. In the **index.d.ts** file, export the native API and verify the result on ArkTS.
  ```
  // Export the addition calculation APIs provided on the Native side
  export const nativeAdd: (a: number, b: number) => number;
  ```
  Call the native-side addition method from ArkTS.
  ```
  // Integrate the SO library on the Native side directly to complete the addition operation
  let result = testNapi.nativeAdd(Number(this.paramX), Number(this.paramY));
  ```

**Figure 1** Demo

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4/v3/J5QETOz0R5uiRn5z7k2ZQQ/en-us_image_0000002828550661.png?HW-CC-KV=V1&HW-CC-Date=20261205T130510Z&HW-CC-Expire=31536000000&HW-CC-Sign=CF7B5B27F97C3A89C6A2060CD6F285AE52144FAE5F6D499E76186DB20CC887BB)

#### Calling dlopen to Reference an .so Library

**How to implement**

Add the .so library to the project, pass the sandbox path of the .so library from ArkTS to native, and call **dlopen** to parse the .so library on the native side and call its functions. Note that only the .so library built in C can be referenced in this way. Therefore, you must use **extern "C" {}** to enclose the .h header file used for generating the .so library.

**How to develop**

The following walks you through on how to reference an .so library used for subtraction calculations.

1. Place the .so library file in the **entry/libs** directory of the related architecture.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b4/v3/xkJP0Ht-Snybsb-bcdfkkg/en-us_image_0000002828670593.png?HW-CC-KV=V1&HW-CC-Date=20261205T130510Z&HW-CC-Expire=31536000000&HW-CC-Sign=8D133F75105E6F2C1306BA187DB630502D9AE8045533E483455B326323C8526F)
2. On the ArkTS side, transfer the [app sandbox directory](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/app-sandbox-directory) of the so library to the native side.
  Use the sandbox path of the .so library instead of the actual path.
  To ensure user privacy security, dlopen provides the namespace isolation capability. The dynamic libraries that can be loaded by an application are restricted by the namespace. Generally, an application can load only the dynamic libraries in the application installation package directory /data/storage/el1/bundle and the built-in dynamic libraries provided by the system. If a dynamic library in a custom path is loaded, the error message "MUSL-LDSO bundlename E Open absolute_path library: check ns accessible failed, pathname libxxx.so namespace moduleNs_default" is displayed.
  ```
  let projectPath = this.getUIContext().getHostContext()!.bundleCodeDir; // Get the project path
  let abiPath = deviceInfo.abiList === 'x86_64' ? 'x86_64' : 'arm64';
  let soLibPath = `${projectPath}/libs/${abiPath}/libnativeSub.so`;
  ```
3. Include **dlfcn.h** on the native side and call **dlopen** to parse the .so library and perform the subtraction operation.
  ```
  typedef double (*Sub)(double, double);
  static napi_value NAPI_Global_nativeSub(napi_env env, napi_callback_info info) {
      size_t argc = 3;
      napi_value args[3] = {nullptr};
      napi_get_cb_info(env, info, &argc, args, nullptr, nullptr);
      double value0;
      napi_get_value_double(env, args[0], &value0);
      double value1;
      napi_get_value_double(env, args[1], &value1);
      size_t length = 0;
      napi_status status = napi_get_value_string_utf8(env, args[2], nullptr, 0, &length);
      if (status != napi_ok) {
          return nullptr;
      }
      char *path = new char[length + 1];
      std::memset(path, 0, length + 1);
      napi_get_value_string_utf8(env, args[2], path, length + 1, &length); // Get the SO library path information
      void *handle = dlopen(path, RTLD_LAZY);                              // Open a SO library and get the path
      napi_value result = nullptr;
      Sub sub_func = (Sub)dlsym(handle, "sub"); // Get the function named sub
      status = napi_create_double(env, sub_func(value0, value1), &result);
      delete[] path;
      dlclose(handle); // Remember to close the SO library
      if (status != napi_ok) {
          return nullptr;
      }
      return result;
  }
  
  EXTERN_C_START
  static napi_value Init(napi_env env, napi_value exports) {
      napi_property_descriptor desc[] = {
          // ...
          {"nativeSub", nullptr, NAPI_Global_nativeSub, nullptr, nullptr, nullptr, napi_default, nullptr}};
      napi_define_properties(env, exports, sizeof(desc) / sizeof(desc[0]), desc);
      return exports;
  }
  EXTERN_C_END
  ```
4. In the **index.d.ts** file, export the native API and verify the result on ArkTS.
  ```
  // Export the subtraction calculation interface provided by the Native side
  export const nativeSub: (a: number, b: number, path: string) => number;
  ```
  Call **nativeSub** from ArkTS to perform subtraction.
  ```
  // Integrate the SO library on the Native side by dlopen to complete the subtraction operation
  let result = testNapi.nativeSub(Number(this.paramX), Number(this.paramY), soLibPath);
  ```

**Figure 2** Demo

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1c/v3/nuEmGIucRyOKv2C4ng0vSA/en-us_image_0000002800270706.png?HW-CC-KV=V1&HW-CC-Date=20261205T130510Z&HW-CC-Expire=31536000000&HW-CC-Sign=52A8C3A90C994555BB8FD42559EAC390FB560BEFF76D9877E04888702F849DCB)

#### Referencing a Third-Party .so Library on the ArkTS Side

The process of importing a third-party .so library on the ArkTS side involves the following two parts:

Develop functions, compile them to create an .so library, and adapt the .so library to the native environment. For details, see [Building an NDK Project with CMake](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/build-with-ndk-cmake).

Reference the .so library by configuring dynamic module dependencies on the ArkTS side.

#### Referencing an .so Library by Configuring Dynamic Module Dependencies

**How to implement**

Add the .so library and the corresponding native interface file to the project, configure the dynamic module dependency of the .so library in the project, and import the .so library on the ArkTS side. Note that this solution can only reference the .so library that adapts to the native side. Therefore, when compiling and generating the .so library, you need to implement the function and [register the native API with NAPI](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/use-napi-process#implementing-native-apis), and provide the corresponding native API file index.d.ts and configuration file oh-package.json5.

**How to develop**

The following walks you through on how to reference an .so library used for multiplication calculations.

1. Place the .so library file in the **entry/libs** directory of the related architecture.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/37/v3/oF0kRSVWTJypJrrjIPiyhg/en-us_image_0000002800110770.png?HW-CC-KV=V1&HW-CC-Date=20261205T130510Z&HW-CC-Expire=31536000000&HW-CC-Sign=D434D8294C716F75627015624DCC72918E0317FADA954CEE3B86EBB4C89994CC)
2. Create a directory in **src/main/cpp/types** and move **index.d.ts** and **oh-package.json5** in **src/main/cpp/types** of the .so library module to the newly created directory.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/83/v3/i6uC-2xJQzy-F4gEYx0Xvw/en-us_image_0000002828550663.png?HW-CC-KV=V1&HW-CC-Date=20261205T130510Z&HW-CC-Expire=31536000000&HW-CC-Sign=C94C1CA1B41A3EAE7F61E4266BC961889BE23DFB836042015CDEB4443C3B48F7)
3. Declare the root directory of the .so library in the module-level **oh-package.json5**.
  ```
  {
    // ...
    "dependencies": {
      // ...
      // The declared dependency name should match the name of the referenced SO library
      "libmultiply.so": "file:./src/main/cpp/types/libmultiply"
    }
  }
  ```
4. Import the dependency declared in **oh-package.json5** on ArkTS and verify the result.
  ```
  // Integrate the SO library that has been adapted to Native On the ArkTS side to complete the multiplication operation
  let result = multiplyNapi.multiply(Number(this.paramX), Number(this.paramY));
  ```

**Figure 3** Demo

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/97/v3/9mF2OnhwQmya_jrx8s-7xg/en-us_image_0000002828670595.png?HW-CC-KV=V1&HW-CC-Date=20261205T130510Z&HW-CC-Expire=31536000000&HW-CC-Sign=4A539FA8B7B1546825DA88E9E4A846BBC7175B7A33649A344F5F6E80F68A31A1)

#### FAQs

#### How do I build and reference a third-party .so library in a project?

You can create two modules in the project, compile one module to generate an .so library, and use the other module to reference the .so library to verify the result.

**Reference Links**

- Building an NDK Project with CMake
- Building an NDK Project with Prebuilt Libraries

#### Must the .so library file and header file be placed in the directories mentioned above when integrating a third-party .so library?

Not necessarily. In principle, the .so library file and the .h header file can be placed anywhere in the directory of the project that needs to reference the .so library. However, you need to modify the file paths in the project's **CMakeLists.txt** file accordingly. For example, if the **add.h** header file and **libnativeAdd.so** library file are placed in the root directory of **entry**, you must run the **include_directories** command in the **CMakeLists.txt** file to add the root directory of **entry** as the header file path. In addition, modify the path of the .so library to be preloaded in the **target_link_libraries** command.

**Sample code**

```
# src/main/cpp/CMakeLists.txt
include_directories(${NATIVERENDER_ROOT_PATH}/../../..)
target_link_libraries(entry PUBLIC ${NATIVERENDER_ROOT_PATH}/../../../libnativeAdd.so)
```

#### How do I reference a third-party .so library in a pure ArkTS project?

You can configure the .so library as a dynamic dependent module. In addition to placing the .so library file that has been adapted to native in the **entry/libs** directory of the related architecture, you must place the** libc++_xxx.so** library file generated during the compilation of the .so library in this directory.

**Example**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/75/v3/BpmEbhrzQvahTKBSzzx3ug/en-us_image_0000002800270708.png?HW-CC-KV=V1&HW-CC-Date=20261205T130510Z&HW-CC-Expire=31536000000&HW-CC-Sign=944947A5B5FF4DE0DA0D970FDE3881B61A943DA9CB24208C809A210E5CF4C240)![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8b/v3/XwqlTn1NSJWZZGx_tu0c9Q/en-us_image_0000002800110772.png?HW-CC-KV=V1&HW-CC-Date=20261205T130510Z&HW-CC-Expire=31536000000&HW-CC-Sign=4419765881702000FABCC5CDD4626A26DEBD5351E45604E08CA0CA05D438A5CE)

#### Sample Code

- Implementing the Reference of a Dynamic Link Library (.so)

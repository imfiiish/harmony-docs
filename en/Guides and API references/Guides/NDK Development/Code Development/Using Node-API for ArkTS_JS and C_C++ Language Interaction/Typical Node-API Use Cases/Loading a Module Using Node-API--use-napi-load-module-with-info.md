---
title: "Loading a Module Using Node-API"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/use-napi-load-module-with-info
fileName: use-napi-load-module-with-info
lang: en
section: "Guides and API references > Guides > NDK Development > Code Development > Using Node-API for ArkTS/JS and C/C++ Language Interaction > Typical Node-API Use Cases"
updated: "2026-12-02 11:47:00"
---
# Loading a Module Using Node-API

You can use **napi_load_module_with_info** to load a module. After the module is loaded, you can use **napi_get_property** to obtain the variables of the module or use **napi_get_named_property** to obtain the functions of the module. The **napi_load_module_with_info** API can be used in a [new ArkTS runtime environment](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/use-napi-ark-runtime) created by the **napi_create_ark_runtime** API.

#### Function Description

```
napi_status napi_load_module_with_info(napi_env env, const char* path, const char* module_info, napi_value* result);
```

| Parameter | Description |
| --- | --- |
| env | Current VM environment. |
| path | Path of the file or name of the module to load. |
| module_info | Path composed of **bundleName** and **moduleName**. |
| result | Module loaded. |

1. bundleName indicates the project name configured in AppScope/app.json5.
2. moduleName must be set to the module name configured in the module.json5 file in the HAP to which the module belongs.

#### Scenarios Supported by napi_load_module_with_info

| Scenario | Description | Description |
| --- | --- | --- |
| Local project module | Load the module file. | The file path must start with **moduleName**. |
| Local project module | Load the HAR module name. | - |
| Remote package | Load the remote HAR module name. | - |
| Remote package | Load the ohpm package name. | - |
| API | Load **@ohos.** or **@system.**. | - |
| Native library | Load **libNativeLibrary.so**. | - |

1. The module name to be loaded is the entry file, generally index.ets/ts, of the module.
2. To load a HAR to another HAR, ensure that module_info is correct. The value of moduleName must be that of the HAP or HSP.
3. If a third-party package is directly or indirectly used in a HAP/HSP and the third-party package has loaded another module, for example, module A, using napi_load_module_with_info, you must add module A in the dependencies of the HAP/HSP.
4. Calling this API in the signal function is insecure. Direct calling may cause stack overflow.

#### Exception Scenarios

1. When no file is found in the package or the **build-profile.json5** configuration is incorrect during module loading, the error code **napi_generic_failure** is returned and an error log is printed.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/18/v3/qYx4b3vVSXeiYOlGhIkrFg/en-us_image_0000002828550671.png?HW-CC-KV=V1&HW-CC-Date=20261205T130510Z&HW-CC-Expire=31536000000&HW-CC-Sign=4C3996D66C96B2AD37C81D650973C49BA11A11B080295E3BFC9C947F205134E7)
2. The module loading fails due to unexpected behavior on the system side, and **cppcrash** is thrown.

#### How to Use

- Loading a module file

Load a module from a file, as shown in the following ArkTS code.

```
//./src/main/ets/Test.ets
let value = 123;
function test() {
  console.info("Hello HarmonyOS");
}
export {value, test};
```

1. Configure the **build-profile.json5** file of the current module as follows:
  ```
  {
      "buildOption" : {
          "arkOptions" : {
              "runtimeOnly" : {
                  "sources": [
                      "./src/main/ets/Test.ets"
                  ]
              }
          }
      }
  }
  ```
2. Call **napi_load_module_with_info** to load the **Test.ets** file, call the **test()** function, and obtain the variable values.
  When a module file is loaded with **useNormalizedOHMUrl** enabled (the **useNormalizedOHMUrl** field of **strictMode** in the application's **build-profile.json5** file in the same directory as **entry** in the project is set to **true**):
  1. bundleName does not affect the loading logic. The corresponding HAP in the process is intelligently indexed based on the module name. For example, the module can be successfully loaded if bundleName is set to com.example.application1 while the actual bundle name of the project is com.example.application.
  2. The file path must start with packageName, which is the value of name in the oh-package.json5 file of the module.
  ```
  static napi_value loadModule(napi_env env, napi_callback_info info) {
      napi_value result;
      // 1. Use napi_load_module_with_info to load the module in the Test file.
      napi_status status = napi_load_module_with_info(env, "entry/src/main/ets/Test", "com.example.application/entry", &result);
      if (status != napi_ok) {
          return nullptr;
      }
  
      napi_value testFn;
      // 2. Use napi_get_named_property to obtain the test function.
      napi_get_named_property(env, result, "test", &testFn);
      // 3. Use napi_call_function to call the test function.
      napi_call_function(env, result, testFn, 0, nullptr, nullptr);
  
      napi_value value;
      napi_value key;
      std::string keyStr = "value";
      napi_create_string_utf8(env, keyStr.c_str(), keyStr.size(), &key);
      // 4. Use napi_get_property to obtain the value variable.
      napi_get_property(env, result, key, &value);
      return result;
  }
  ```

- Loading a source code HAR module

The **Index.ets** file in the HAR is as follows:

```
//library Index.ets
let value = 123;
function test() {
    console.info("Hello HarmonyOS");
}
export {value, test};
```

1. Configure **dependencies** in the **oh-package.json5** file.
  ```
  {
      "dependencies": {
          "library": "file:../library"
      }
  }
  ```
2. Configure **build-profile.json5** for the module that uses **library**.
  ```
  {
      "buildOption" : {
          "arkOptions" : {
              "runtimeOnly" : {
                  "packages": [
                      "library"
                  ]
              }
          }
      }
  }
  ```
3. Call **napi_load_module_with_info** to load **library**, call the **test** function, and obtain the variable values.
  ```
  static napi_value loadModule(napi_env env, napi_callback_info info) {
      napi_value result;
      // 1. Call napi_load_module_with_info to load library.
      napi_status status = napi_load_module_with_info(env, "library", "com.example.application/entry", &result);
      if (status != napi_ok) {
         return nullptr;
      }
  
      napi_value testFn;
      // 2. Call napi_get_named_property to obtain the test function.
      napi_get_named_property(env, result, "test", &testFn);
      // 3. Call napi_call_function to invoke the test function.
      status = napi_call_function(env, result, testFn, 0, nullptr, nullptr);
      if (status != napi_ok) {
         return nullptr;
      }
  
      napi_value value;
      napi_value key;
      std::string keyStr = "value";
      napi_create_string_utf8(env, keyStr.c_str(), keyStr.size(), &key);
      // 4. Call napi_get_property to obtain a variable value.
      status = napi_get_property(env, result, key, &value);
      if (status != napi_ok) {
         return nullptr;
      }
      return result;
  }
  ```

- Loading a source code HSP module

The **Index.ets** file in the HSP is as follows:

```
//hsp Index.ets
let value = 123;
function test() {
    console.info("Hello World");
}
export {value, test};
```

1. Configure **dependencies** in the **oh-package.json5** file.
  ```
  {
      "dependencies": {
          "hsp": "file:../hsp"
      }
  }
  ```
2. Configure **build-profile.json5** for the module that uses the HSP.
  ```
  {
      "buildOption" : {
          "arkOptions" : {
              "runtimeOnly" : {
                  "packages": [
                      "hsp"
                  ]
              }
          }
      }
  }
  ```
3. Call **napi_load_module_with_info** to load the HSP, call the **test** function, and obtain the **value** variable.
  ```
  static napi_value loadModule(napi_env env, napi_callback_info info) {
      napi_value result;
      // 1. Call napi_load_module_with_info to load the HSP.
      napi_status status = napi_load_module_with_info(env, "hsp", "com.example.application/entry", &result);
      if (status != napi_ok) {
          return nullptr;
      }
  
      napi_value testFn;
      // 2. Call napi_get_named_property to obtain the test function.
      status = napi_get_named_property(env, result, "test", &testFn);
      if (status != napi_ok) {
          return nullptr;
      }
      // 3. Call napi_call_function to invoke the test function.
      status = napi_call_function(env, result, testFn, 0, nullptr, nullptr);
      if (status != napi_ok) {
          return nullptr;
      }
  
      napi_value value;
      napi_value key;
      std::string keyStr = "value";
      napi_create_string_utf8(env, keyStr.c_str(), keyStr.size(), &key);
      // 4. Call napi_get_property to obtain a variable value.
      status = napi_get_property(env, result, key, &value);
      if (status != napi_ok) {
          return nullptr;
      }
      return result;
  }
  ```

- Loading a remote HAR module name

1. Configure **dependencies** in the **oh-package.json5** file.
  ```
  {
      "dependencies": {
          "@ohos/hypium": "1.0.16"
      }
  }
  ```
2. Configure **build-profile.json5** for the module that uses @ohos/hypium.
  ```
  {
      "buildOption" : {
          "arkOptions" : {
              "runtimeOnly" : {
                  "packages": [
                      "@ohos/hypium"
                  ]
              }
          }
      }
  }
  ```
3. Call **napi_load_module_with_info** to load **@ohos/hypium** and obtain the **DEFAULT** variable.
  ```
  static napi_value loadModule(napi_env env, napi_callback_info info) {
      napi_value result;
      // 1. Call napi_load_module_with_info to load @ohos/hypium.
      napi_status status = napi_load_module_with_info(env, "@ohos/hypium", "com.example.application/entry", &result);
      if (status != napi_ok) {
         return nullptr;
      }
  
      napi_value key;
      std::string keyStr = "DEFAULT";
      napi_create_string_utf8(env, keyStr.c_str(), keyStr.size(), &key);
      // 2. Call napi_get_property to obtain the DEFAULT variable.
      napi_value defaultValue;
      napi_get_property(env, result, key, &defaultValue);
      return result;
  }
  ```

- Loading an ohpm package name

1. Configure **dependencies** in the **oh-package.json5** file.
  ```
  {
      "dependencies": {
          "json5": "^2.2.3"
      }
  }
  ```
2. Configure **build-profile.json5** for the module that uses the .json5 file.
  ```
  {
      "buildOption" : {
          "arkOptions" : {
              "runtimeOnly" : {
                  "packages": [
                      "json5"
                  ]
              }
          }
      }
  }
  ```
3. Call **napi_load_module_with_info** to load **json5** and call the **stringify** function.
  ```
  static napi_value loadModule(napi_env env, napi_callback_info info) {
      napi_value result;
      // 1. Call napi_load_module_with_info to load json5.
      napi_status status = napi_load_module_with_info(env, "json5", "com.example.application/entry", &result);
      if (status != napi_ok) {
         return nullptr;
      }
  
      napi_value key;
      std::string keyStr = "default";
      napi_create_string_utf8(env, keyStr.c_str(), keyStr.size(), &key);
      // 2. Call napi_get_property to obtain the default object.
      napi_value defaultValue;
      napi_get_property(env, result, key, &defaultValue);
  
      napi_value stringifyFn;
      // 3. Call napi_get_named_property to obtain the stringify function.
      napi_get_named_property(env, defaultValue, "stringify", &stringifyFn);
      // 4. Call napi_call_function to invoke the stringify function.
      napi_value argStr;
      std::string text = "call json5 stringify";
      napi_create_string_utf8(env, text.c_str(), text.size(), &argStr);
      napi_value args[1] = {argStr};
  
      napi_value returnValue;
      napi_call_function(env, defaultValue, stringifyFn, 1, args, &returnValue);
      return result;
  }
  ```

- Loading an API module

```
static napi_value loadModule(napi_env env, napi_callback_info info) {
    // 1. Call napi_load_module_with_info to load the @ohos.hilog module.
    napi_value result;
    napi_status status = napi_load_module_with_info(env, "@ohos.hilog", nullptr, &result);
    if (status != napi_ok) {
        return nullptr;
    }

    // 2. Call napi_get_named_property to obtain the info function.
    napi_value infoFn;
    status = napi_get_named_property(env, result, "info", &infoFn);
    if (status != napi_ok) {
        return nullptr;
    }

    napi_value tag;
    std::string formatStr = "test";
    napi_create_string_utf8(env, formatStr.c_str(), formatStr.size(), &tag);

    napi_value outputString;
    std::string str = "Hello HarmonyOS";
    napi_create_string_utf8(env, str.c_str(), str.size(), &outputString);

    napi_value flag;
    napi_create_int32(env, 0, &flag);

    napi_value args[3] = {flag, tag, outputString};
    // 3. Call napi_call_function to invoke the info function.
    status = napi_call_function(env, result, infoFn, 3, args, nullptr);
    if (status != napi_ok) {
        return nullptr;
    }
    return result;
}
```

- Loading a native library

The **index.d.ts** file of **libentry.so** is as follows:

```
// index.d.ts
export const add: (a: number, b: number) => number;
```

1. Configure **dependencies** in the **oh-package.json5** file.
  ```
  {
      "dependencies": {
          "libentry.so": "file:../src/main/cpp/types/libentry"
      }
  }
  ```
2. Configure **build-profile.json5** for the module that uses **libentry.so**.
  ```
  {
      "buildOption" : {
          "arkOptions" : {
              "runtimeOnly" : {
                  "packages": [
                      "libentry.so"
                  ]
              }
          }
      }
  }
  ```
3. Call **napi_load_module_with_info** to load **libentry.so** and call the **add** function.
  ```
  static constexpr int INT_NUM_2 = 2; // Integer 2
  static constexpr int INT_NUM_3 = 3; // Integer 3
  
  static napi_value loadModule(napi_env env, napi_callback_info info) {
      napi_value result;
      // 1. Call napi_load_module_with_info to load libentry.so.
      napi_status status = napi_load_module_with_info(env, "libentry.so", "com.example.application/entry", &result);
      if (status != napi_ok) {
          return nullptr;
      }
  
      napi_value addFn;
      // 2. Call napi_get_named_property to obtain the add function.
      napi_get_named_property(env, result, "add", &addFn);
  
      napi_value a;
      napi_value b;
      napi_create_int32(env, INT_NUM_2, &a);
      napi_create_int32(env, INT_NUM_3, &b);
      napi_value args[2] = {a, b};
      // 3. Call napi_call_function to invoke the add function.
      napi_value returnValue;
      napi_call_function(env, result, addFn, INT_NUM_2, args, &returnValue);
      return result;
  }
  ```

- Loading another HAR module to a HAR

For example, load **har2** to **har1**. The **Index.ets** file of **har2** is as follows:

```
//har2 Index.ets
let value = 123;
function test() {
  console.info("Hello HarmonyOS");
}
export {value, test};
```

1. Configure **dependencies** in the **oh-package.json5** file of **har1**.
  ```
  {
      "dependencies": {
          "har2": "file:../har2"
      }
  }
  ```
2. Configure the **build-profile.json5** file for **har1**.
  ```
  {
      "buildOption" : {
          "arkOptions" : {
              "runtimeOnly" : {
                  "packages": [
                      "har2"
                  ]
              }
          }
      }
  }
  ```
3. Call **napi_load_module_with_info** to load **har2** to **har1**, call the **test** function, and obtain the variable **value**.
  ```
  static napi_value loadModule(napi_env env, napi_callback_info info) {
      napi_value result;
      // 1. Call napi_load_module_with_info to load har2. Note that moduleName is that of the HAP where the module is located.
      napi_status status = napi_load_module_with_info(env, "har2", "com.example.application/entry", &result);
      if (status != napi_ok) {
          return nullptr;
      }
  
      napi_value testFn;
      // 2. Call napi_get_named_property to obtain the test function.
      status = napi_get_named_property(env, result, "test", &testFn);
      if (status != napi_ok) {
          return nullptr;
      }
      // 3. Call napi_call_function to invoke the test function.
      status = napi_call_function(env, result, testFn, 0, nullptr, nullptr);
      if (status != napi_ok) {
          return nullptr;
      }
  
      napi_value value;
      napi_value key;
      std::string keyStr = "value";
      napi_create_string_utf8(env, keyStr.c_str(), keyStr.size(), &key);
      // 4. Call napi_get_property to obtain a variable value.
      status = napi_get_property(env, result, key, &value);
      if (status != napi_ok) {
          return nullptr;
      }
      return result;
  }
  ```

---
title: "How do I use ArkTS APIs of other modules from the native side?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-ndk-20
fileName: faqs-ndk-20
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > NDK > NDK Development"
updated: "2026-05-15 01:46:54"
---
# How do I use ArkTS APIs of other modules from the native side?

**Question**

The system provides some ArkTS APIs without the corresponding NDK APIs. How do I use these ArkTS APIs when implementing service logic in C++?

**Answer**

You can use **napi_load_module** to call the APIs defined in an ArkTS file. The procedure is as follows:

1. Use napi_load_module to load the target module.
2. Use napi_get_named_property to obtain the module property.
3. Use napi_call_function to call the APIs.
  Sample code:

Declare the APIs in ArkTS.

```
// src/main/ets/pages/Test.ets
let value = 123;
function test() {
  console.log('Hello HarmonyOS');
}
export {value, test};
```

Configure the **build-profile.json5** file of the module as follows:

Note that the configuration is performed in the module-level **build-profile.json5** file, not the project-level **build-profile.json5** file. In addition, ensure that the **sources** item is set to the correct path of the **Test.ets** file.

```
"buildOption": {
  "externalNativeOptions": {
    "path": "./src/main/cpp/CMakeLists.txt",
    "arguments": "",
    "cppFlags": "",
  },
  "arkOptions": {
    "runtimeOnly": {
      "sources": [
        "./src/main/ets/pages/Test.ets"
      ]
    }
  },
},
```

Use **napi_load_module** to load the module from the **Test** file, call the **test()** function, and obtain the variable *value*.

```
#include "napi/native_api.h" 
#include <string> 
 
static napi_value LoadModule(napi_env env, napi_callback_info info) { 
    napi_value result; 
    // 1. Load modules from the Test file using napi_load_module 
    napi_status status = napi_load_module(env, "ets/pages/Test", &result); 
    napi_value testFn; 
    // 2. Use napi_get_named_property to obtain the test function 
    napi_get_named_property(env, result, "test", &testFn); 
    // 3. Call the function test using napi_call_function 
    napi_call_function(env, result, testFn, 0, nullptr, nullptr); 
    napi_value value; 
    napi_value key; 
    std::string keyStr = "value"; 
    napi_create_string_utf8(env, keyStr.c_str(), keyStr.size(), &key); 
    // 4. Get variable value using napi_get_property 
    napi_get_property(env, result, key, &value); 
    return value; 
}
```

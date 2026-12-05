---
title: "What is the loading process of ModuleManager?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkts-109
fileName: faqs-arkts-109
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > ArkTS > ArkTS Programming Language"
updated: "2026-05-15 01:47:03"
---
# What is the loading process of ModuleManager?

napi_module is a struct that contains the information required for module registration. The definition is as follows:

```
static napi_module demoModule = {
  .nm_version = 1, // Nm version number, default value is 1, type is int
  .nm_flags = 0, // Nm identifier, type unsigned int
  .nm_filename = nullptr, // File name, not currently paid attention to, use default value, type is char*
  .nm_register_func = Init, // Specify the entry function for nm, type napi_addon_register_func
  .nm_modname = "entry", // Specify the module name for TS page import, type char*
  .nm_priv = ((void*)0),  // Not paying attention for now, just use the default, type is void*
  .reserved = { 0 } // Not paying attention for now, just use the default value, type is void*
};
```

In **requireNapi**, during module loading using **loadNativeModule**, **FindNativeModuleByCache** is called to search for the target module in the cache. If the target module is found in the cache, **GetNativeModulePath** is used to concatenate the .so file path, and then **LoadModuleLibrary** is used to open the. so file. If the file is not found in the cache, **dlopen** is used to open the .so file. With the .so file open, the **extern "C" __attribute__((constructor)) void RegisterModule(void)** function in the native code is called to load the native module. Subsequently, **static napi_value Init(napi_env env, napi_value export)** is called to perform the registration process and return an export JS object. This object includes the native methods provided by the developers, enabling them to call these methods on the JS side. The following figure shows the module loading process.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a/v3/CjbUSnBERTKojAaT02uX4Q/en-us_image_0000002229604001.png?HW-CC-KV=V1&HW-CC-Date=20261205T130705Z&HW-CC-Expire=31536000000&HW-CC-Sign=A3C35C1292B3B2BEA0DD213E5AC2819F1D2B58F52F484189779C9391EA4AE875)

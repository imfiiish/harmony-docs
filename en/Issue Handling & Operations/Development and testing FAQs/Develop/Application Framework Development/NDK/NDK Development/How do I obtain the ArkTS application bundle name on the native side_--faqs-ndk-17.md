---
title: "How do I obtain the ArkTS application bundle name on the native side?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-ndk-17
fileName: faqs-ndk-17
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > NDK > NDK Development"
updated: "2026-05-15 01:46:53"
---
# How do I obtain the ArkTS application bundle name on the native side?

**Question**

How is the ArkTS application bundle name obtained in a native API called from ArkTS?

**Answer**

You can use the Native Bundle API to obtain application information, including the bundle name and application ID. The dependency **libbundle_ndk.z.so** must be added to the **CMakeLists** file.

Sample code:

```
#include "CGetAppPackageName.h" 
#include "napi/native_api.h" 
#include <bundle/native_interface_bundle.h> 
#include <cstdlib> 
#include "hilog/log.h" 
#define LOG_TAG "Pure" 
 
napi_value CGetAppPackageName::GetCurrentApplicationPackageName(napi_env env, napi_callback_info info) 
{ 
    // Call the Native interface to obtain application information 
    OH_NativeBundle_ApplicationInfo nativeApplicationInfo = OH_NativeBundle_GetCurrentApplicationInfo(); 
    // Convert the application package name obtained by the Native interface to the bundleName property in the JS object 
    napi_value bundleName; 
    napi_create_string_utf8(env, nativeApplicationInfo.bundleName, NAPI_AUTO_LENGTH, &bundleName); 
    OH_LOG_INFO(LOG_APP, "napi get application package name: %{public}s", nativeApplicationInfo.bundleName); 
    // Finally, to prevent memory leaks, manually release
    free(nativeApplicationInfo.bundleName); 
    return nullptr; 
}
```

For more information, see:

[Native Bundle Development](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/native-bundle-guidelines)

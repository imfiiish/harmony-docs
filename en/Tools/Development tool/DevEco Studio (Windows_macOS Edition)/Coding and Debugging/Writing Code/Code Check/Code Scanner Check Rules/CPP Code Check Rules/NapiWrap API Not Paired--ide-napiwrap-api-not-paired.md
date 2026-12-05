---
title: "NapiWrap API Not Paired"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-napiwrap-api-not-paired
fileName: ide-napiwrap-api-not-paired
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Scanner Check Rules > CPP Code Check Rules"
updated: "2026-12-03 06:51:58"
---
# NapiWrap API Not Paired

Pair **napi_wrap** with **napi_remove_wrap** properly when using **napi_wrap** in Node-API to associate a native C++ object with a JavaScript object. Otherwise, the native object cannot be reclaimed, causing memory leaks.

#### Rule Configuration

```
// rules.json

{
  "rules": {
     "cpp": {
       "ResourceLeak": [
         {
           "ruleId": "NapiWrap API Not Paired",
           "severity": "error",
           "skip": false
         }
       ]
     }
   }
}
```

#### Example of Correct Code

```
// Positive example

#include "napi/native_api.h"
class MyNativeClass {
public:
    MyNativeClass() { }
    ~MyNativeClass() { }
};
static void DerefItem(napi_env env, void *data, void *hint)
{
    MyNativeClass *obj = reinterpret_cast<MyNativeClass *>(data);
    if (obj != nullptr) {
        delete obj;
    }
}
static void WrapObject(napi_env env, napi_callback_info info) 
{
    napi_value thisVar;
    napi_get_cb_info(env, info, nullptr, nullptr, &thisVar, nullptr);
    napi_ref* result;
    MyNativeClass* nativeObj = new MyNativeClass();
    
    // Wrap the object.
    napi_wrap(env, thisVar, nativeObj, DerefItem, nullptr, result);
    
    void* nativePtr = nullptr;
    napi_get_cb_info(env, info, nullptr, nullptr, &thisVar, nullptr);
    // Logic processing.
    // ......
    
    
    napi_remove_wrap(env, thisVar, &nativePtr);  // Properly release the object.
    
    if (nativePtr != nullptr) {
        delete static_cast<MyNativeClass*>(nativePtr);
    }
}
```

#### Example of Incorrect Code

```
// Negative example

#include "napi/native_api.h"
class MyNativeClass {
public:
    MyNativeClass() { }
    ~MyNativeClass() { }
};
static void DerefItem(napi_env env, void *data, void *hint)
{
    MyNativeClass *obj = reinterpret_cast<MyNativeClass *>(data);
    if (obj != nullptr) {
        delete obj;
    }
}
static void WrapObject(napi_env env, napi_callback_info info) 
{
    napi_value thisVar;
    napi_get_cb_info(env, info, nullptr, nullptr, &thisVar, nullptr);
    napi_ref* result;
    MyNativeClass* nativeObj = new MyNativeClass();
    
    // Wrap the object.
    napi_wrap(env, thisVar, nativeObj, DerefItem, nullptr, result);
    // Not released - memory leak!
}
```

For details about how to configure Code Scanner check rules, see [Using codescanner](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-command-line-codescanner).

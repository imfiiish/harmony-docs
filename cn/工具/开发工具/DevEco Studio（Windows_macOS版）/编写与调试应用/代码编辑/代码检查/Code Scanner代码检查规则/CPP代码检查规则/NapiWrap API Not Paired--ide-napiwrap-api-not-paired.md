---
title: "NapiWrap API Not Paired"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-napiwrap-api-not-paired
fileName: ide-napiwrap-api-not-paired
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 编写与调试应用 > 代码编辑 > 代码检查 > Code Scanner代码检查规则 > CPP代码检查规则"
updated: "2026-11-28 01:34:48"
---
# NapiWrap API Not Paired

在Node-API中使用napi_wrap将C++原生对象关联到JavaScript对象时，需要正确配对使用napi_wrap和napi_remove_wrap，以避免原生对象无法回收，造成内存泄漏。

#### 规则配置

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

#### 正例

```
// 正例代码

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
    
    // 申请包装
    napi_wrap(env, thisVar, nativeObj, DerefItem, nullptr, result);
    
    void* nativePtr = nullptr;
    napi_get_cb_info(env, info, nullptr, nullptr, &thisVar, nullptr);
    // 逻辑操作
    // ......
    
    
    napi_remove_wrap(env, thisVar, &nativePtr);  // 正确释放
    
    if (nativePtr != nullptr) {
        delete static_cast<MyNativeClass*>(nativePtr);
    }
}
```

#### 反例

```
// 反例代码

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
    
    // 申请包装
    napi_wrap(env, thisVar, nativeObj, DerefItem, nullptr, result);
    // 未释放 - 内存泄漏！
}
```

Code Scanner代码检查规则的配置指导请参考[1.6.3 代码检查工具（codescanner）](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-command-line-codescanner)

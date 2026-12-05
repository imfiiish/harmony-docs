---
title: "NapiPromise API Not Paired"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-napipromise-api-not-paired
fileName: ide-napipromise-api-not-paired
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 编写与调试应用 > 代码编辑 > 代码检查 > Code Scanner代码检查规则 > CPP代码检查规则"
updated: "2026-11-28 01:34:48"
---
# NapiPromise API Not Paired

使用napi_create_promise()创建的Promise后，需使用napi_resolve_deferred()或napi_reject_deferred()调用deferred进行释放，避免Promise对象和相关资源无法回收，造成内存泄漏。

#### 规则配置

```
// rules.json

{
  "rules": {
     "cpp": {
       "ResourceLeak": [
         {
           "ruleId": "NapiPromise API Not Paired",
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
static void CreateAndResolvePromise(napi_env env, napi_callback_info info) 
{
    napi_deferred deferred;
    napi_value promise;
    
    napi_create_promise(env, &deferred, &promise);
    
    // 逻辑操作
    // ......
    
    // 正确 resolve Promise
    napi_resolve_deferred(env, deferred, promise);
}
static void CreateAndRejectPromise(napi_env env, napi_callback_info info) 
{
    napi_deferred deferred;
    napi_value promise;
    
    napi_create_promise(env, &deferred, &promise);
    
    // 逻辑操作
    // ......
    
    // 正确 reject Promise
    napi_reject_deferred(env, deferred, promise);
}
```

#### 反例

```
// 反例代码

#include "napi/native_api.h"
static void CreatePromiseWithoutResolve(napi_env env, napi_callback_info info) 
{
    napi_deferred deferred;
    napi_value promise;
    
    napi_create_promise(env, &deferred, &promise);
    
    // 创建了 Promise 但从未 resolve 或 reject
}
```

Code Scanner代码检查规则的配置指导请参考[1.6.3 代码检查工具（codescanner）](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-command-line-codescanner)

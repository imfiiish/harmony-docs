---
title: "NapiPromise API Not Paired"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-napipromise-api-not-paired
fileName: ide-napipromise-api-not-paired
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Scanner Check Rules > CPP Code Check Rules"
updated: "2026-12-03 06:51:58"
---
# NapiPromise API Not Paired

Call **napi_resolve_deferred()** or **napi_reject_deferred()** in a timely manner after use to release the **deferred** handle for the **Promise** object created via **napi_create_promise()**. Otherwise, the Promise object and related resources cannot be reclaimed, causing memory leaks.

#### Rule Configuration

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

#### Example of Correct Code

```
// Positive example

#include "napi/native_api.h"
static void CreateAndResolvePromise(napi_env env, napi_callback_info info) 
{
    napi_deferred deferred;
    napi_value promise;
    
    napi_create_promise(env, &deferred, &promise);
    
    // Logic processing.
    // ......
    
    // Properly resolve the Promise object.
    napi_resolve_deferred(env, deferred, promise);
}
static void CreateAndRejectPromise(napi_env env, napi_callback_info info) 
{
    napi_deferred deferred;
    napi_value promise;
    
    napi_create_promise(env, &deferred, &promise);
    
    // Logic processing.
    // ......
    
    // Properly reject the Promise object.
    napi_reject_deferred(env, deferred, promise);
}
```

#### Example of Incorrect Code

```
// Negative example

#include "napi/native_api.h"
static void CreatePromiseWithoutResolve(napi_env env, napi_callback_info info) 
{
    napi_deferred deferred;
    napi_value promise;
    
    napi_create_promise(env, &deferred, &promise);
    
    // A promise is created but never resolved or rejected.
}
```

For details about how to configure Code Scanner check rules, see [Using codescanner](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-command-line-codescanner).

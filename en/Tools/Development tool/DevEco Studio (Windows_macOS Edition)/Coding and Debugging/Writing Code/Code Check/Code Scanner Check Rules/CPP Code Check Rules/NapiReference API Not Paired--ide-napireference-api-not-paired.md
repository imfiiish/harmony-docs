---
title: "NapiReference API Not Paired"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-napireference-api-not-paired
fileName: ide-napireference-api-not-paired
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Scanner Check Rules > CPP Code Check Rules"
updated: "2026-12-03 06:51:58"
---
# NapiReference API Not Paired

Call **napi_delete_reference()** in a timely manner after use to release the reference created via **napi_create_reference()**. Otherwise, the JavaScript objects cannot be reclaimed, causing memory leaks.

#### Rule Configuration

```
// rules.json

{
  "rules": {
     "cpp": {
       "ResourceLeak": [
         {
           "ruleId": "NapiReference API Not Paired",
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
static void SaveJSObject(napi_env env, napi_callback_info info) 
{
    size_t argc = 1;
    napi_value args[1];
    napi_get_cb_info(env, info, &argc, args, nullptr, nullptr);
    napi_ref jsRef = nullptr;
    
    // Reference created but not properly released - memory leak!
    napi_create_reference(env, args[0], 1, &jsRef);
    
    // Logic processing.
    // ......
    
    if (jsRef != nullptr) {
        napi_delete_reference(env, jsRef);  // Properly release the reference.
        jsRef = nullptr;
    }
}
```

#### Example of Incorrect Code

```
// Negative example

#include "napi/native_api.h"
static void SaveJSObject(napi_env env, napi_callback_info info) 
{
    size_t argc = 1;
    napi_value args[1];
    napi_get_cb_info(env, info, &argc, args, nullptr, nullptr);
    napi_ref jsRef = nullptr;
    
    napi_create_reference(env, args[0], 1, &jsRef);
    
    // Reference created but not properly released - memory leak!
}
```

For details about how to configure Code Scanner check rules, see [Using codescanner](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-command-line-codescanner).

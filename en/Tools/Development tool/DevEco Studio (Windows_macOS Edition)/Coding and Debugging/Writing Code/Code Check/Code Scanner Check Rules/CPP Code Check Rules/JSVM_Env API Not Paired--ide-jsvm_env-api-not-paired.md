---
title: "JSVM_Env API Not Paired"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-jsvm_env-api-not-paired
fileName: ide-jsvm_env-api-not-paired
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Scanner Check Rules > CPP Code Check Rules"
updated: "2026-12-03 06:51:57"
---
# JSVM_Env API Not Paired

Call **OH_JSVM_DestroyEnv()** in a timely manner after use to destroy the JSVM environment created via **OH_JSVM_CreateEnv()**. Otherwise, the environment object and its resources cannot be reclaimed, causing memory leaks.

#### Rule Configuration

```
// rules.json

{
  "rules": {
     "cpp": {
       "ResourceLeak": [
         {
           "ruleId": "JSVM_Env API Not Paired",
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

#include <ark_runtime/jsvm.h>
void CreateAndDestroyEnv(JSVM_VM vm) 
{
    JSVM_Env env = nullptr;
    
    JSVM_Status status = OH_JSVM_CreateEnv(vm, 0, nullptr, &env);
    
    if (status != JSVM_OK || env == nullptr) {
        return;
    }
    
    // Use the environment object.
    
    // Properly destroy the environment object.
    OH_JSVM_DestroyEnv(env);
}
```

#### Example of Incorrect Code

```
// Negative example

#include <ark_runtime/jsvm.h>
void CreateEnvWithoutDestroy(JSVM_VM vm) 
{
    JSVM_Env env = nullptr;
    // Create an environment object.
    OH_JSVM_CreateEnv(vm, 0, nullptr, &env);
    
    if (env == nullptr) {
        return;
    }
    
    // Use the environment object.
    
    // Not destroyed - memory leak!
}
```

For details about how to configure Code Scanner check rules, see [Using codescanner](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-command-line-codescanner).

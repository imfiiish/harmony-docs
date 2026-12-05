---
title: "JSVM_EnvScope API Not Paired"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-jsvm_envscope-api-not-paired
fileName: ide-jsvm_envscope-api-not-paired
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Scanner Check Rules > CPP Code Check Rules"
updated: "2026-12-03 06:51:58"
---
# JSVM_EnvScope API Not Paired

Call **OH_JSVM_CloseEnvScope()** in a timely manner after use to close the environment scope opened via **OH_JSVM_OpenEnvScope()**. Otherwise, the objects within the scope cannot be reclaimed, causing memory leaks.

#### Rule Configuration

```
// rules.json

{
  "rules": {
     "cpp": {
       "ResourceLeak": [
         {
           "ruleId": "JSVM_EnvScope API Not Paired",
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
void OpenScopeWithClose(JSVM_Env env) 
{
    JSVM_EnvScope scope;
    
    if (OH_JSVM_OpenEnvScope(env, &scope) == JSVM_OK) {
        // Perform JSVM operations within the scope.
        
        // Properly close the scope.
        OH_JSVM_CloseEnvScope(env, scope);
    }
}
```

#### Example of Incorrect Code

```
// Negative example

#include <ark_runtime/jsvm.h>
void OpenScopeWithoutClose(JSVM_Env env) 
{
    JSVM_EnvScope scope;
    
    // Open a scope.
    OH_JSVM_OpenEnvScope(env, &scope);
    
    // Perform JSVM operations within the scope.
    
    // Not closed - memory leak!
}
```

For details about how to configure Code Scanner check rules, see [Using codescanner](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-command-line-codescanner).

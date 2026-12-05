---
title: "JSVM_Reference_Conut API Not Paired"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-jsvm_reference_conut-api-not-paired
fileName: ide-jsvm_reference_conut-api-not-paired
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Scanner Check Rules > CPP Code Check Rules"
updated: "2026-12-03 06:51:58"
---
# JSVM_Reference_Conut API Not Paired

Call **OH_JSVM_DeleteReference()** in a timely manner after use to delete the JSVM reference created via **OH_JSVM_CreateReference()**. Otherwise, the JavaScript values cannot be reclaimed, causing memory leaks.

#### Rule Configuration

```
// rules.json

{
  "rules": {
     "cpp": {
       "ResourceLeak": [
         {
           "ruleId": "JSVM_Reference_Conut API Not Paired",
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
void CreateRefWithDelete(JSVM_Env env, JSVM_Value value) 
{
    // Create a JavaScript object.
    JSVM_Value obj = nullptr;
    OH_JSVM_CreateObject(env, &obj);
    OH_JSVM_CreateStringUtf8(env, "UseReference", JSVM_AUTO_LENGTH, &value);
    OH_JSVM_SetNamedProperty(env, obj, "name", value);
    
    JSVM_Ref ref = nullptr;
    // Create a reference to the JavaScript object.
    JSVM_Status status = OH_JSVM_CreateReference(env, obj, 1, &ref);
    if (status != JSVM_OK) {
        return;
    }
    
    // Use the reference.
    
    // Correctly delete the reference.
    OH_JSVM_DeleteReference(env, ref);
    ref = nullptr;
}
```

#### Example of Incorrect Code

```
// Negative example

#include <ark_runtime/jsvm.h>
void CreateRefWithoutDelete(JSVM_Env env, JSVM_Value value) 
{
    // Create a JavaScript object.
    JSVM_Value obj = nullptr;
    OH_JSVM_CreateObject(env, &obj);
    OH_JSVM_CreateStringUtf8(env, "UseReference", JSVM_AUTO_LENGTH, &value);
    OH_JSVM_SetNamedProperty(env, obj, "name", value);
    
    JSVM_Ref ref = nullptr;
    // Create a reference to the JavaScript object.
    JSVM_Status status = OH_JSVM_CreateReference(env, obj, 1, &ref);
    if (status != JSVM_OK) {
        return;
    }
    
    // Use the reference.
    // Not deleted - memory leak!
}
```

For details about how to configure Code Scanner check rules, see [Using codescanner](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-command-line-codescanner).

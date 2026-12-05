---
title: "JSVM_Reference API Not Paired"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-jsvm_reference-api-not-paired
fileName: ide-jsvm_reference-api-not-paired
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Scanner Check Rules > CPP Code Check Rules"
updated: "2026-12-03 06:51:58"
---
# JSVM_Reference API Not Paired

Call **OH_JSVM_ReferenceUnref()** in a timely manner after use to decrement the reference count correspondingly, which was incremented via **OH_JSVM_ReferenceRef()**. Otherwise, the JavaScript objects cannot be reclaimed, causing memory leaks.

#### Rule Configuration

```
// rules.json

{
  "rules": {
     "cpp": {
       "ResourceLeak": [
         {
           "ruleId": "JSVM_Reference API Not Paired",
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
void IncreaseRefWithDecrease(JSVM_Env env) 
{
    // Create a JavaScript object.
    JSVM_Value obj = nullptr;
    OH_JSVM_CreateObject(env, &obj);
    JSVM_Value value = nullptr;
    OH_JSVM_CreateStringUtf8(env, "UseReference", JSVM_AUTO_LENGTH, &value);
    OH_JSVM_SetNamedProperty(env, obj, "name", value);
    
    JSVM_Ref ref = nullptr;
    // Create a reference to the JavaScript object.
    JSVM_Status status = OH_JSVM_CreateReference(env, obj, 1, &ref);
    if (status != JSVM_OK) {
        return;
    }
    // Increase the reference count.
    uint32_t result = 0u;
    OH_JSVM_ReferenceRef(env, ref, &result);
    
    // Use the JavaScript reference.
    
    // Decrement the reference count and return the new reference count.
    uint32_t num = 0u;
    OH_JSVM_ReferenceUnref(env, ref, &num);
    
    // When the reference is no longer required, call OH_JSVM_DeleteReference to delete it.
    status = OH_JSVM_DeleteReference(env, ref);
}
```

#### Example of Incorrect Code

```
// Negative example

#include <ark_runtime/jsvm.h>
void IncreaseRefWithoutDecrease(JSVM_Env env) 
{
    // Create a JavaScript object.
    JSVM_Value obj = nullptr;
    OH_JSVM_CreateObject(env, &obj);
    JSVM_Value value = nullptr;
    OH_JSVM_CreateStringUtf8(env, "UseReference", JSVM_AUTO_LENGTH, &value);
    OH_JSVM_SetNamedProperty(env, obj, "name", value);
    
    JSVM_Ref ref = nullptr;
    // Create a reference to the JavaScript object.
    JSVM_Status status = OH_JSVM_CreateReference(env, obj, 1, &ref);
    if (status != JSVM_OK) {
        return;
    }
    // Increase the reference count.
    uint32_t result = 0u;
    OH_JSVM_ReferenceRef(env, ref, &result);
    
    // Use the JavaScript reference.
    
    // Reference count not decremented - memory leak!
}
```

For details about how to configure Code Scanner check rules, see [Using codescanner](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-command-line-codescanner).

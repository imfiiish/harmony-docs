---
title: "DDK_Ashmem API Not Paired"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ddk_ashmem-api-not-paired
fileName: ide-ddk_ashmem-api-not-paired
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Scanner Check Rules > CPP Code Check Rules"
updated: "2026-12-03 06:51:52"
---
# DDK_Ashmem API Not Paired

Call **OH_DDK_DestroyAshmem()** in a timely manner after use to destroy the shared memory created using **OH_DDK_CreateAshmem()**. Otherwise, the shared memory resources cannot be reclaimed, causing memory leaks.

This rule applies to 2-in-1 devices.

#### Rule Configuration

```
// rules.json

{
  "rules": {
     "cpp": {
       "ResourceLeak": [
         {
           "ruleId": "DDK_Ashmem API Not Paired",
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

#include "ddk/ddk_api.h"
void CreateAshmemWithDestroy() 
{
    const uint8_t *name = (uint8_t*)"shared_mem";
    uint32_t size = 1024;
    DDK_Ashmem *ashmem;
    
    // Create an Ashmem object.
    DDK_RetCode ret = OH_DDK_CreateAshmem(name, size, &ashmem);
    
    if (ret != DDK_SUCCESS || ashmem == nullptr) {
        return;
    }
    
    // Use Ashmem to share data across processes...
    
    // Properly destroy the Ashmem object.
    OH_DDK_DestroyAshmem(ashmem);
}
```

#### Example of Incorrect Code

```
// Negative example

#include "ddk/ddk_api.h"
void CreateAshmemWithoutDestroy() 
{
    const uint8_t *name = (uint8_t*)"shared_mem";
    uint32_t size = 1024;
    DDK_Ashmem *ashmem;
    
    // Create an Ashmem object.
    DDK_RetCode ret = OH_DDK_CreateAshmem(name, size, &ashmem);
    
    if (ret != DDK_SUCCESS || ashmem == nullptr) {
        return;
    }
    
    // Use the Ashmem object.
    // Not destroyed - memory leak!
}
```

For details about how to configure Code Scanner check rules, see [Using codescanner](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-command-line-codescanner).

#### Example of Incorrect Code

```
// Negative example
#include "web/arkweb_scheme_handler.h"
void CreateResponseWithoutDestroy()
{
    ArkWeb_Response *response;
    // Create an ArkWeb response object.
    OH_ArkWeb_CreateResponse(&response);
    
    if (response == nullptr) {
        return;
    }
    
    // Use the response object.
    
    // Not destroyed - memory leak!
}
```

For details about how to configure Code Scanner check rules, see [Using codescanner](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-command-line-codescanner).

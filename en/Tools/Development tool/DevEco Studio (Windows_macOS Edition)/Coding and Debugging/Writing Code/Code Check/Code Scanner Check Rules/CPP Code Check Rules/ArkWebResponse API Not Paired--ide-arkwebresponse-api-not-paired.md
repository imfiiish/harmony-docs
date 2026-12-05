---
title: "ArkWebResponse API Not Paired"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-arkwebresponse-api-not-paired
fileName: ide-arkwebresponse-api-not-paired
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Scanner Check Rules > CPP Code Check Rules"
updated: "2026-12-03 06:51:51"
---
# ArkWebResponse API Not Paired

Call **OH_ArkWeb_DestroyResponse()** in a timely manner after use to destroy the ArkWeb response object created using **OH_ArkWeb_CreateResponse()** and prevent memory leaks.

#### Rule Configuration

```
// rules.json

{
  "rules": {
     "cpp": {
       "ResourceLeak": [
         {
           "ruleId": "ArkWebResponse API Not Paired",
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

#include "web/arkweb_scheme_handler.h"
void CreateResponseWithDestroy()
{
    ArkWeb_Response *response;
    // Create an ArkWeb response object.
    OH_ArkWeb_CreateResponse(&response);
    
    if (response == nullptr) {
        return;
    }
    
    // Set the response content.
    
    // Properly destroy the response object.
    OH_ArkWeb_DestroyResponse(response);
}
```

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

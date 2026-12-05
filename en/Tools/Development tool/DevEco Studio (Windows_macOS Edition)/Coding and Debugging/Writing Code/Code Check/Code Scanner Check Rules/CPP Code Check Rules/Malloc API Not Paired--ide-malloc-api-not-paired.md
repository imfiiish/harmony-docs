---
title: "Malloc API Not Paired"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-malloc-api-not-paired
fileName: ide-malloc-api-not-paired
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Scanner Check Rules > CPP Code Check Rules"
updated: "2026-12-03 06:51:58"
---
# Malloc API Not Paired

Call **free()** in a timely manner after use to release the memory allocated via **malloc()**, **calloc()**, or **realloc()**. Otherwise, the allocated resources cannot be reclaimed, causing memory leaks.

#### Rule Configuration

```
// rules.json

{
  "rules": {
     "cpp": {
       "ResourceLeak": [
         {
           "ruleId": "Malloc API Not Paired",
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

#include <stdlib.h>
void AllocateMemoryWithFree() 
{
    int *arr = (int *)malloc(100 * sizeof(int));
    
    if (arr == nullptr) {
        return;
    }
    
    arr[0] = 10;
    
    // Properly release the memory.
    free(arr);
    arr = nullptr;
}
void AllocateWithCallocWithFree() 
{
    char *buffer = (char *)calloc(256, sizeof(char));
    
    if (buffer == nullptr) {
        return;
    }
    
    // Use the buffer.
    
    // Properly release the memory.
    free(buffer);
    buffer = nullptr;
}
```

#### Example of Incorrect Code

```
// Negative example

#include <stdlib.h>
void AllocateMemoryWithoutFree() 
{
    // Allocate memory using malloc.
    int *arr = (int *)malloc(100 * sizeof(int));
    
    if (arr == nullptr) {
        return;
    }
    
    arr[0] = 10;
    
    // Not released - memory leak!
}
void AllocateWithCallocWithoutFree() 
{
    // Allocate memory using calloc.
    char *buffer = (char *)calloc(256, sizeof(char));
    
    if (buffer == nullptr) {
        return;
    }
    
    // Use the buffer.
    
    // Not released - memory leak!
}
```

For details about how to configure Code Scanner check rules, see [Using codescanner](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-command-line-codescanner).

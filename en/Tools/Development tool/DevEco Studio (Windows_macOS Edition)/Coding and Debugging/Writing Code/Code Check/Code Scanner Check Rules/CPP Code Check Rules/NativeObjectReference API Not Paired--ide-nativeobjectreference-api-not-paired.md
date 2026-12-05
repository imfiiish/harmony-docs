---
title: "NativeObjectReference API Not Paired"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-nativeobjectreference-api-not-paired
fileName: ide-nativeobjectreference-api-not-paired
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Scanner Check Rules > CPP Code Check Rules"
updated: "2026-12-03 06:51:58"
---
# NativeObjectReference API Not Paired

Call **OH_NativeWindow_NativeObjectUnreference()** in a timely manner after use to decrement the reference count correspondingly, which was incremented via **OH_NativeWindow_NativeObjectReference()** or **OH_NativeWindow_GetLastFlushedBufferV2()**. Otherwise, the objects cannot be reclaimed, causing memory leaks.

#### Rule Configuration

```
// rules.json

{
  "rules": {
     "cpp": {
       "ResourceLeak": [
         {
           "ruleId": "NativeObjectReference API Not Paired",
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

#include "native_window/external_window.h"
void IncreaseRefWithDecrease() 
{
    OHNativeWindow *window;
    
    // Obtain an OHNativeWindow instance.
    
    OH_NativeWindow_NativeObjectReference(window);
    
    // Logic processing.
    
    OH_NativeWindow_NativeObjectUnreference(window);
}
void BufferV2WithtDecrease(int *fenceFd, float matrix[16]) 
{
    OHNativeWindow *window;
    OHNativeWindowBuffer *buffer;
    
    // Obtain an OHNativeWindow instance.
    
    OH_NativeWindow_GetLastFlushedBufferV2(window, &buffer, fenceFd, matrix);
    
    // Logic processing.
    
    OH_NativeWindow_NativeObjectUnreference(buffer);
}
```

#### Example of Incorrect Code

```
// Negative example

#include "native_window/external_window.h"
void IncreaseRefWithoutDecrease() 
{
    OHNativeWindow *window;
    
    // Obtain an OHNativeWindow instance.
    
    // Increment the reference count.
    OH_NativeWindow_NativeObjectReference(window);
    
    // Use the window object.
    // Not unreferenced; reference count not decremented accordingly - memory leak!
}
```

For details about how to configure Code Scanner check rules, see [Using codescanner](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-command-line-codescanner).

---
title: "NativeWindowRequestBuffer API Not Paired"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-nativewindowrequestbuffer-api-not-paired
fileName: ide-nativewindowrequestbuffer-api-not-paired
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Scanner Check Rules > CPP Code Check Rules"
updated: "2026-12-03 06:51:58"
---
# NativeWindowRequestBuffer API Not Paired

Call **OH_NativeWindow_NativeWindowFlushBuffer()** to submit the buffer after requesting it via **OH_NativeWindow_NativeWindowRequestBuffer()** to manage the buffer lifecycle. Otherwise, the buffer cannot be reclaimed, causing a memory leak.

#### Rule Configuration

```
// rules.json

{
  "rules": {
     "cpp": {
       "ResourceLeak": [
         {
           "ruleId": "NativeWindowRequestBuffer API Not Paired",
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
void RequestAndFlushBuffer(OHNativeWindow *window) 
{
    OHNativeWindowBuffer *buffer = nullptr;
    int fenceFd = -1;
    
    int ret = OH_NativeWindow_NativeWindowRequestBuffer(window, &buffer, &fenceFd);
    
    if (ret != 0 || buffer == nullptr) {
        return;
    }
    
    // Fill the buffer.
    
    // Properly submit the buffer.
    Region region = {nullptr, 0};  // The entire buffer has been updated.
    OH_NativeWindow_NativeWindowFlushBuffer(window, buffer, fenceFd, region);
}
```

#### Example of Incorrect Code

```
// Negative example

#include "native_window/external_window.h"
void RequestBufferWithoutFlush(OHNativeWindow *window) 
{
    OHNativeWindowBuffer *buffer = nullptr;
    int fenceFd = -1;
    
    // Request a buffer.
    int ret = OH_NativeWindow_NativeWindowRequestBuffer(window, &buffer, &fenceFd);
    
    if (ret != 0 || buffer == nullptr) {
        return;
    }
    
    // Fill the buffer.
    // Unflushed - memory leak!
}
```

For details about how to configure Code Scanner check rules, see [Using codescanner](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-command-line-codescanner).

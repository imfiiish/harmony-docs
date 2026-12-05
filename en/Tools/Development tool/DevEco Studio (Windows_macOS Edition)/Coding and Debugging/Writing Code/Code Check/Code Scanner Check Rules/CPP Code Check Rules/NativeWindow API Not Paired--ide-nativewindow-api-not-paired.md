---
title: "NativeWindow API Not Paired"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-nativewindow-api-not-paired
fileName: ide-nativewindow-api-not-paired
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Scanner Check Rules > CPP Code Check Rules"
updated: "2026-12-03 06:51:58"
---
# NativeWindow API Not Paired

Call **OH_NativeWindow_DestroyNativeWindow()** in a timely manner after use to release the native window object read from **Parcel()** via **OH_NativeWindow_ReadFromParcel** or created from **Surface()** via**OH_NativeWindow_CreateNativeWindowFromSurfaceId**. Otherwise, the window object cannot be reclaimed, causing memory leaks.

#### Rule Configuration

```
// rules.json

{
  "rules": {
     "cpp": {
       "ResourceLeak": [
         {
           "ruleId": "NativeWindow API Not Paired",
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
void ReadWindowFromParcelWithDestroy(OHIPCParcel *parcel) 
{
    // Read the window object from Parcel.
    OHNativeWindow *window;
    int32_t state = OH_NativeWindow_ReadFromParcel(parcel, &window);
    
    if (state != 0 || window == nullptr) {
        return;
    }
    
    // Use the window object.
    
    // Properly destroy the window object.
    OH_NativeWindow_DestroyNativeWindow(window);
}
void ReadWindowFromSurfaceIdWithDestroy(uint64_t surfaceId) 
{
    // Read the window object from Surface.
    OHNativeWindow *window;
    int32_t state = OH_NativeWindow_CreateNativeWindowFromSurfaceId(surfaceId, &window);
    
    if (state != 0 || window == nullptr) {
        return;
    }
    
    // Use the window object.
    
    // Properly destroy the window object.
    OH_NativeWindow_DestroyNativeWindow(window);
}
```

#### Example of Incorrect Code

```
// Negative example

#include "native_window/external_window.h"
void ReadWindowFromParcelWithoutDestroy(OHIPCParcel *parcel) 
{
    // Read the window object from Parcel.
    OHNativeWindow *window;
    int32_t state = OH_NativeWindow_ReadFromParcel(parcel, &window);
    
    if (state != 0 || window == nullptr) {
        return;
    }
    
    // Use the window object.
    
    // Not released - memory leak!
}
```

For details about how to configure Code Scanner check rules, see [Using codescanner](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-command-line-codescanner).

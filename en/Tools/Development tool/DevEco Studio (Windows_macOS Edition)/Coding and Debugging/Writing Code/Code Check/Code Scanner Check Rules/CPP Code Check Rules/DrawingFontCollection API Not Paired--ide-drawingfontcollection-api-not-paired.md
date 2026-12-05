---
title: "DrawingFontCollection API Not Paired"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-drawingfontcollection-api-not-paired
fileName: ide-drawingfontcollection-api-not-paired
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Scanner Check Rules > CPP Code Check Rules"
updated: "2026-12-03 06:51:54"
---
# DrawingFontCollection API Not Paired

Call **OH_Drawing_DestroyFontCollection()** in a timely manner after use to release the font collection created by **OH_Drawing_CreateFontCollection()** or **OH_Drawing_CreateSharedFontCollection()** and prevent memory leaks.

#### Rule Configuration

```
// rules.json

{
  "rules": {
     "cpp": {
       "ResourceLeak": [
         {
           "ruleId": "DrawingFontCollection API Not Paired",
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

#include "native_drawing/drawing_font_collection.h"
void ProcessFontWithDestroy() 
{
    OH_Drawing_FontCollection *fontCollection = OH_Drawing_CreateFontCollection();
    
    if (fontCollection == nullptr) {
        return;
    }
    
    // Use the fontCollection object.
    
    // Properly destroy the object.
    OH_Drawing_DestroyFontCollection(fontCollection);
}
void ProcessSharedFontCollection() 
{
    OH_Drawing_FontCollection *sharedFont = OH_Drawing_CreateSharedFontCollection();
    
    if (sharedFont == nullptr) {
        return;
    }
    
    // Use the sharedFont object.
    
    // Properly destroy the object.
    OH_Drawing_DestroyFontCollection(sharedFont);
}
```

#### Example of Incorrect Code

```
// Negative example

#include "native_drawing/drawing_font_collection.h"
void ProcessFontWithoutDestroy() 
{
    // Create a fontCollection object.
    OH_Drawing_FontCollection *fontCollection = OH_Drawing_CreateFontCollection();
    
    if (fontCollection == nullptr) {
        return;
    }
    
    // Use the fontCollection object.
    
    // Not released - memory leak!
}
```

For details about how to configure Code Scanner check rules, see [Using codescanner](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-command-line-codescanner).

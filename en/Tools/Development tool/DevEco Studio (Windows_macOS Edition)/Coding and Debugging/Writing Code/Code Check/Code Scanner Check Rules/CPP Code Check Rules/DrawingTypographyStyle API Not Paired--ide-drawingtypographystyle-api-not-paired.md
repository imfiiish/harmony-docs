---
title: "DrawingTypographyStyle API Not Paired"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-drawingtypographystyle-api-not-paired
fileName: ide-drawingtypographystyle-api-not-paired
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Scanner Check Rules > CPP Code Check Rules"
updated: "2026-12-03 06:51:54"
---
# DrawingTypographyStyle API Not Paired

Call **OH_Drawing_DestroyTypographyStyle()** in a timely manner after use to release the typography style object created using **OH_Drawing_CreateTypographyStyle()**. Otherwise, the object resources cannot be reclaimed, causing memory leaks.

#### Rule Configuration

```
// rules.json

{
  "rules": {
     "cpp": {
       "ResourceLeak": [
         {
           "ruleId": "DrawingTypographyStyle API Not Paired",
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
#
// Positive example

#include <native_drawing/drawing_text_typography.h>

void CreateTypographyStyleWithDestroy() 
{
    OH_Drawing_TypographyStyle* style = OH_Drawing_CreateTypographyStyle();

    if (style == nullptr) {
        return;
    }

    // Use the style to set typography parameters.

    // Properly destroy the typography style object.
    OH_Drawing_DestroyTypographyStyle(style);
}
```

#### Example of Incorrect Code

```
// Negative example

#include <native_drawing/drawing_text_typography.h>
void CreateTypographyStyleWithoutDestroy()
{
    // Create a typography style object.
    OH_Drawing_TypographyStyle* style = OH_Drawing_CreateTypographyStyle();
    
    if (style == nullptr) {
        return;
    }
    
    // Use the style object.
    // Not released - memory leak!
}
```

For details about how to configure Code Scanner check rules, see [Using codescanner](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-command-line-codescanner).

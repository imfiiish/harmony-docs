---
title: "DrawingFontCollection API Not Paired"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-drawingfontcollection-api-not-paired
fileName: ide-drawingfontcollection-api-not-paired
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 编写与调试应用 > 代码编辑 > 代码检查 > Code Scanner代码检查规则 > CPP代码检查规则"
updated: "2026-11-28 01:34:40"
---
# DrawingFontCollection API Not Paired

使用OH_Drawing_CreateFontCollection()或OH_Drawing_CreateSharedFontCollection()创建的字体集合，使用完毕后，需及时调用OH_Drawing_DestroyFontCollection()进行释放，避免字体资源无法回收，造成内存泄漏。

#### 规则配置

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

#### 正例

```
// 正例代码

#include "native_drawing/drawing_font_collection.h"
void ProcessFontWithDestroy() 
{
    OH_Drawing_FontCollection *fontCollection = OH_Drawing_CreateFontCollection();
    
    if (fontCollection == nullptr) {
        return;
    }
    
    // 使用 fontCollection...
    
    // 正确销毁
    OH_Drawing_DestroyFontCollection(fontCollection);
}
void ProcessSharedFontCollection() 
{
    OH_Drawing_FontCollection *sharedFont = OH_Drawing_CreateSharedFontCollection();
    
    if (sharedFont == nullptr) {
        return;
    }
    
    // 使用 sharedFont...
    
    // 正确销毁
    OH_Drawing_DestroyFontCollection(sharedFont);
}
```

#### 反例

```
// 反例代码

#include "native_drawing/drawing_font_collection.h"
void ProcessFontWithoutDestroy() 
{
    // 创建字体集合
    OH_Drawing_FontCollection *fontCollection = OH_Drawing_CreateFontCollection();
    
    if (fontCollection == nullptr) {
        return;
    }
    
    // 使用 fontCollection...
    
    // 未释放 - 内存泄漏！
}
```

Code Scanner代码检查规则的配置指导请参考[1.6.3 代码检查工具（codescanner）](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-command-line-codescanner)

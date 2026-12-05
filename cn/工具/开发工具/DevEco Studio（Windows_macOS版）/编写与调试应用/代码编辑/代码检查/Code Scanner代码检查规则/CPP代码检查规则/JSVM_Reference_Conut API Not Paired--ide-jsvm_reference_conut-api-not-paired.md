---
title: "JSVM_Reference_Conut API Not Paired"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-jsvm_reference_conut-api-not-paired
fileName: ide-jsvm_reference_conut-api-not-paired
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 编写与调试应用 > 代码编辑 > 代码检查 > Code Scanner代码检查规则 > CPP代码检查规则"
updated: "2026-11-28 01:34:48"
---
# JSVM_Reference_Conut API Not Paired

使用OH_JSVM_CreateReference()创建的JSVM引用，使用完毕后，需及时调用OH_JSVM_DeleteReference()进行删除，避免JavaScript值无法回收，造成内存泄漏。

#### 规则配置

```
// rules.json

{
  "rules": {
     "cpp": {
       "ResourceLeak": [
         {
           "ruleId": "JSVM_Reference_Conut API Not Paired",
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

#include <ark_runtime/jsvm.h>
void CreateRefWithDelete(JSVM_Env env, JSVM_Value value) 
{
    // 创建 JavaScript 对象
    JSVM_Value obj = nullptr;
    OH_JSVM_CreateObject(env, &obj);
    OH_JSVM_CreateStringUtf8(env, "UseReference", JSVM_AUTO_LENGTH, &value);
    OH_JSVM_SetNamedProperty(env, obj, "name", value);
    
    JSVM_Ref ref = nullptr;
    // 创建对JavaScript对象的引用
    JSVM_Status status = OH_JSVM_CreateReference(env, obj, 1, &ref);
    if (status != JSVM_OK) {
        return;
    }
    
    // 使用 ref...
    
    // 正确删除引用
    OH_JSVM_DeleteReference(env, ref);
    ref = nullptr;
}
```

#### 反例

```
// 反例代码

#include <ark_runtime/jsvm.h>
void CreateRefWithoutDelete(JSVM_Env env, JSVM_Value value) 
{
    // 创建 JavaScript 对象
    JSVM_Value obj = nullptr;
    OH_JSVM_CreateObject(env, &obj);
    OH_JSVM_CreateStringUtf8(env, "UseReference", JSVM_AUTO_LENGTH, &value);
    OH_JSVM_SetNamedProperty(env, obj, "name", value);
    
    JSVM_Ref ref = nullptr;
    // 创建对JavaScript对象的引用
    JSVM_Status status = OH_JSVM_CreateReference(env, obj, 1, &ref);
    if (status != JSVM_OK) {
        return;
    }
    
    // 使用 ref...
    // 未删除 - 内存泄漏！
}
```

Code Scanner代码检查规则的配置指导请参考[1.6.3 代码检查工具（codescanner）](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-command-line-codescanner)

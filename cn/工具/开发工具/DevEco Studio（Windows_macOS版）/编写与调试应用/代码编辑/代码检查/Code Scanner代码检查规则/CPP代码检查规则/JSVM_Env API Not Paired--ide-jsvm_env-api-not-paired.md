---
title: "JSVM_Env API Not Paired"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-jsvm_env-api-not-paired
fileName: ide-jsvm_env-api-not-paired
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 编写与调试应用 > 代码编辑 > 代码检查 > Code Scanner代码检查规则 > CPP代码检查规则"
updated: "2026-11-28 01:34:47"
---
# JSVM_Env API Not Paired

使用OH_JSVM_CreateEnv()创建的 JSVM 环境，使用完毕后，需及时调用OH_JSVM_DestroyEnv()进行销毁，避免环境对象及其资源无法回收，造成内存泄漏。

#### 规则配置

```
// rules.json

{
  "rules": {
     "cpp": {
       "ResourceLeak": [
         {
           "ruleId": "JSVM_Env API Not Paired",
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
void CreateAndDestroyEnv(JSVM_VM vm) 
{
    JSVM_Env env = nullptr;
    
    JSVM_Status status = OH_JSVM_CreateEnv(vm, 0, nullptr, &env);
    
    if (status != JSVM_OK || env == nullptr) {
        return;
    }
    
    // 使用 env...
    
    // 正确销毁环境
    OH_JSVM_DestroyEnv(env);
}
```

#### 反例

```
// 反例代码

#include <ark_runtime/jsvm.h>
void CreateEnvWithoutDestroy(JSVM_VM vm) 
{
    JSVM_Env env = nullptr;
    // 创建环境
    OH_JSVM_CreateEnv(vm, 0, nullptr, &env);
    
    if (env == nullptr) {
        return;
    }
    
    // 使用 env...
    
    // 销毁 - 内存泄漏！
}
```

Code Scanner代码检查规则的配置指导请参考[1.6.3 代码检查工具（codescanner）](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-command-line-codescanner)

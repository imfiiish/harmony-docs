---
title: "JSVM_EnvScope API Not Paired"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-jsvm_envscope-api-not-paired
fileName: ide-jsvm_envscope-api-not-paired
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 编写与调试应用 > 代码编辑 > 代码检查 > Code Scanner代码检查规则 > CPP代码检查规则"
updated: "2026-11-28 01:34:47"
---
# JSVM_EnvScope API Not Paired

使用OH_JSVM_OpenEnvScope()打开的环境作用域，使用完毕后，需及时调用OH_JSVM_CloseEnvScope()进行关闭，避免作用域内的对象无法回收，造成内存泄漏。

#### 规则配置

```
// rules.json

{
  "rules": {
     "cpp": {
       "ResourceLeak": [
         {
           "ruleId": "JSVM_EnvScope API Not Paired",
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
void OpenScopeWithClose(JSVM_Env env) 
{
    JSVM_EnvScope scope;
    
    if (OH_JSVM_OpenEnvScope(env, &scope) == JSVM_OK) {
        // 在作用域内进行 JSVM 操作...
        
        // 正确关闭作用域
        OH_JSVM_CloseEnvScope(env, scope);
    }
}
```

#### 反例

```
// 反例代码

#include <ark_runtime/jsvm.h>
void OpenScopeWithoutClose(JSVM_Env env) 
{
    JSVM_EnvScope scope;
    
    // 打开作用域
    OH_JSVM_OpenEnvScope(env, &scope);
    
    // 在作用域内进行 JSVM 操作...
    
    // 未关闭 - 内存泄漏！
}
```

Code Scanner代码检查规则的配置指导请参考[1.6.3 代码检查工具（codescanner）](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-command-line-codescanner)

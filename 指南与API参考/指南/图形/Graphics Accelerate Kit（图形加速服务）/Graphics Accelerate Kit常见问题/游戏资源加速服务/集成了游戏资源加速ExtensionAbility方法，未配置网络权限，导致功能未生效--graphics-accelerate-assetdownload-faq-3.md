---
title: "集成了游戏资源加速ExtensionAbility方法，未配置网络权限，导致功能未生效"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/graphics-accelerate-assetdownload-faq-3
fileName: graphics-accelerate-assetdownload-faq-3
lang: cn
section: "指南与API参考 > 指南 > 图形 > Graphics Accelerate Kit（图形加速服务） > Graphics Accelerate Kit常见问题 > 游戏资源加速服务"
updated: "2026-11-30 07:05:07"
---
# 集成了游戏资源加速ExtensionAbility方法，未配置网络权限，导致功能未生效

未配置网络权限将出现如下异常日志：

```
ohos.permission.INTERNET check failed
```

请开发者在“src/main/module.json5”的requestPermissions层级中添加网络权限。

```
{
  "module": {
    // ...
    "requestPermissions": [
      {
        "name": "ohos.permission.INTERNET"
      }
    ]
  }
}
```

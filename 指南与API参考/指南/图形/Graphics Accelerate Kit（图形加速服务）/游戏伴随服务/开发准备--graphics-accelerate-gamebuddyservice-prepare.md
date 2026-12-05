---
title: "开发准备"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/graphics-accelerate-gamebuddyservice-prepare
fileName: graphics-accelerate-gamebuddyservice-prepare
lang: cn
section: "指南与API参考 > 指南 > 图形 > Graphics Accelerate Kit（图形加速服务） > 游戏伴随服务"
updated: "2026-11-30 07:04:55"
---
# 开发准备

请先参考[应用开发准备](https://developer.huawei.com/consumer/cn/doc/harmonyos-guides/application-dev-overview)完成基本准备工作，再继续以下开发准备项。

#### 配置游戏伴随服务权限

在“src/main/module.json5”的requestPermissions层级中配置游戏伴随服务权限。

```
{
    "module":
    {
        // ...
        "requestPermissions":
        [
            {
                "name": "ohos.permission.ACCESS_GAME_BUDDY_SERVICE",
                "reason": "$string:accessGameBuddyService"
            }
        ]
    }
}
```

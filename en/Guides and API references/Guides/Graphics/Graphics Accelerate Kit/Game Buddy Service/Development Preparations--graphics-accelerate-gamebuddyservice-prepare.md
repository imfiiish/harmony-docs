---
title: "Development Preparations"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/graphics-accelerate-gamebuddyservice-prepare
fileName: graphics-accelerate-gamebuddyservice-prepare
lang: en
section: "Guides and API references > Guides > Graphics > Graphics Accelerate Kit > Game Buddy Service"
updated: "2026-12-02 11:47:08"
---
# Development Preparations

Complete the basic preparations by referring to [Application Development Preparations](https://developer.huawei.com/consumer/en/doc/harmonyos-guides/application-dev-overview), and then proceed with the following development preparations.

#### Configuring the Game Companion Service Permission

Configure the game companion service permission in the **requestPermissions** section of **src/main/module.json5**.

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

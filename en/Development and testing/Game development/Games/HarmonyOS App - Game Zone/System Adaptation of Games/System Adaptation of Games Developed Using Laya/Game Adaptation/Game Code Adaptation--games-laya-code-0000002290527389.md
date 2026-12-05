---
title: "Game Code Adaptation"
source: https://developer.huawei.com/consumer/en/doc/doccenter-games/games-laya-code-0000002290527389
fileName: games-laya-code-0000002290527389
lang: en
section: "Development and testing > Game development > Games > HarmonyOS App - Game Zone > System Adaptation of Games > System Adaptation of Games Developed Using Laya > Game Adaptation"
updated: "2026-11-17 12:20:05"
---
# Game Code Adaptation

If your game has code for adapting to different platforms, you need to first determine whether the platform is HarmonyOS 5.0 or later and add the corresponding adaptation code.

```
checkHarmonyOS() {
let os = Laya.Browser.window.
conch.config.getOS();
return os == 'Conch-ohos';
}
```

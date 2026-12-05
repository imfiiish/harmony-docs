---
title: "Engine Adaptation"
source: https://developer.huawei.com/consumer/en/doc/doccenter-games/games-2dx-engine-0000002296118926
fileName: games-2dx-engine-0000002296118926
lang: en
section: "Development and testing > Game development > Games > HarmonyOS App - Game Zone > System Adaptation of Games > System Adaptation of Games Developed Using Cocos2d-x > Game Adaptation"
updated: "2026-11-17 12:20:05"
---
# Engine Adaptation

Incrementally integrate the code that is adapted to HarmonyOS 5.0 or later in the corresponding engine version into your game engine. The details are as follows:

- Add the macro definition for HarmonyOS 5.0 or later.
- Adapt the platform branches involved in modules such as audio, base, and platform to HarmonyOS 5.0 or later.
- lua-bindings/spidermonkey script adaptation (involved in Lua and JS projects).
- Third-party libraries for HarmonyOS 5.0 or later.
- Add new files and third-party library directories to CMakeList, and link third-party libraries and system libraries of HarmonyOS 5.0 or later.
- Copy the engine sample project of the game language (C++/Lua/JS) to the project directory, which is usually located in the same directory as those for other platforms.

---
title: "Overview of Using Cocos2d-x"
source: https://developer.huawei.com/consumer/en/doc/doccenter-games/games-2dx-introduction-0000002256151836
fileName: games-2dx-introduction-0000002256151836
lang: en
section: "Development and testing > Game development > Games > HarmonyOS App - Game Zone > System Adaptation of Games > System Adaptation of Games Developed Using Cocos2d-x"
updated: "2026-11-17 12:20:02"
---
# Overview of Using Cocos2d-x

This section describes how to adapt games based on the Cocos2d-x architecture to HarmonyOS 5.0 and later versions.

#### Adaptation Principles

The adaptation of the Cocos2d-x engine to HarmonyOS 5.0 and later versions mainly involves the modules shown in the following figure, including Cocos2d C++ Engine, C++ APIs, Lua Engine, Lua binding, JS VM (SpiderMonkey), JS Binding, and Native Platform (OpenHarmony platform), as well as third-party libraries.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/83/v3/jSZQaRtwT4KRrPlvRiw3TA/en-us_image_0000002382054801.png?HW-CC-KV=V1&HW-CC-Date=20261205T130655Z&HW-CC-Expire=31536000000&HW-CC-Sign=08CD1DCDB3E73AB34B684E6F57B12F115BAED357C1881E467B531750DC38EDE5)

The following table describes the main modules and principles.

| Module | HarmonyOS Adaptation |
| --- | --- |
| Adaptation of Cocos2d-x core C++ code | Use the HarmonyOS NDK for recompilation. |
| Adaptation of some third-party open-source libraries on which Cocos2d-x depends | Use the HarmonyOS NDK for recompilation. |
| HarmonyOS adaptation of system APIs connected to Cocos2d-x | The HarmonyOS NDK provides C++ system APIs, which can be directly called at the C++ layer.The HarmonyOS NDK provides only JS system APIs, which are connected using the NAPI framework of HarmonyOS. |
| Adaptation of the Lua engine | Use the HarmonyOS NDK for recompilation. |
| JS engine adaptation | Cocos2d-x is preconfigured with SpiderMonkey, a JS engine, while HarmonyOS uses the ArkJS engine. For JS games of Cocos2d-x, the essential principle is that the JS game service logic code runs by calling the rendering, physics, audio, and video capability APIs at the C++ layer of Cocos2d-x. In different JS engines, the implementation schemes for JS to call C++ APIs are different. Therefore, special adaptation is required for ArkJS. |

#### Adaptation Process

The process of adapting a Cocos2d-x game to HarmonyOS 5.0 or later is as follows.

| No. | Operation | Description |
| --- | --- | --- |
| 1 | [Preparing for Adaptation](https://developer.huawei.com/consumer/en/doc/doccenter-games/games-2dx-preparation-0000002255894088) | To ensure smooth adaptation to HarmonyOS 5.0 or later, make necessary preparations in advance. |
| 2 | [Game Adaptation](https://developer.huawei.com/consumer/en/doc/doccenter-games/games-2dx-works-0000002314916974) | Perform engine adaptation, game code adaptation, and system capability adaptation. |
| 3 | [Third-Party SDK Code Isolation](https://developer.huawei.com/consumer/en/doc/doccenter-games/games-2dx-isolate-third-library-0000002296285206) | Isolate (split) the SDKs used in the game and remove the SDKs that are not supported. |
| 4 | [Third-Party Library Adaptation](https://developer.huawei.com/consumer/en/doc/doccenter-games/games-2dx-adapt-third-library-0000002290527381) | Compile the third-party libraries used in the game for HarmonyOS 5.0 or later. |
| 5 | [Building a Project](https://developer.huawei.com/consumer/en/doc/doccenter-games/games-2dx-release-0000002255894092) | Build a project of HarmonyOS 5.0 or later for the game in the Cocos2d-x engine. |
| 6 | [Running and Debugging](https://developer.huawei.com/consumer/en/doc/doccenter-games/games-2dx-run-0000002255997160) | Run and debug the game's functions and performance, and submit a release application. |

---
title: "Overview of Using the Laya Engine"
source: https://developer.huawei.com/consumer/en/doc/doccenter-games/games-laya-introduction-0000002290745125
fileName: games-laya-introduction-0000002290745125
lang: en
section: "Development and testing > Game development > Games > HarmonyOS App - Game Zone > System Adaptation of Games > System Adaptation of Games Developed Using Laya"
updated: "2026-11-17 12:20:02"
---
# Overview of Using the Laya Engine

This section describes how to adapt games based on the Laya architecture to HarmonyOS 5.0 and later versions.

#### Adaptation Principles

The adaptation of the Laya engine to HarmonyOS 5.0 and later versions focuses on the C++ Engine, C++ APIs, Native Platform (OpenHarmony platform), and third-party libraries.

The following table describes the main modules and principles of engine adaptation.

| Module | HarmonyOS Adaptation |
| --- | --- |
| Adaptation of core C++ code | Add the HarmonyOS implementation code to the audio, video, and file system modules of the engine at the C++ layer.Use the HarmonyOS NDK for recompilation. |
| Adaptation of some third-party open-source libraries on which the engine depends | Use the HarmonyOS NDK for recompilation. |
| HarmonyOS adaptation of the interconnected system APIs | The HarmonyOS NDK provides C++ system APIs, which can be directly called at the C++ layer.The HarmonyOS NDK provides only JS system APIs, which are connected using the NAPI framework of HarmonyOS. |
| JS engine adaptation | HarmonyOS uses the JSVM engine to execute JS scripts. |

#### Adaptation Process

The process of adapting a Laya game to HarmonyOS 5.0 or later is as follows.

| No. | Operation | Description |
| --- | --- | --- |
| 1 | [Preparing for Adaptation](https://developer.huawei.com/consumer/en/doc/doccenter-games/games-laya-preparation-0000002290574301) | To ensure smooth adaptation to HarmonyOS 5.0 or later, make necessary preparations in advance. |
| 2 | [Game Adaptation](https://developer.huawei.com/consumer/en/doc/doccenter-games/games-laya-works-0000002348716069) | Perform game code adaptation and system capability adaptation. |
| 3 | [Third-Party Library Adaptation](https://developer.huawei.com/consumer/en/doc/doccenter-games/games-laya-adapt-third-library-0000002255894096) | Compile the third-party libraries used in the game for HarmonyOS 5.0 or later. |
| 4 | [Building a Project](https://developer.huawei.com/consumer/en/doc/doccenter-games/games-laya-release-0000002290574305) | Build a project of HarmonyOS 5.0 or later for the game in the Laya engine. |
| 5 | [Running and Debugging](https://developer.huawei.com/consumer/en/doc/doccenter-games/games-laya-run-0000002290527397) | Run and debug the game's functions and performance, and submit a release application. |

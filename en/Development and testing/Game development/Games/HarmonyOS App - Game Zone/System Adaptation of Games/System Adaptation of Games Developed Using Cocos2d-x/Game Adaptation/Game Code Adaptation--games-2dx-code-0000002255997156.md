---
title: "Game Code Adaptation"
source: https://developer.huawei.com/consumer/en/doc/doccenter-games/games-2dx-code-0000002255997156
fileName: games-2dx-code-0000002255997156
lang: en
section: "Development and testing > Game development > Games > HarmonyOS App - Game Zone > System Adaptation of Games > System Adaptation of Games Developed Using Cocos2d-x > Game Adaptation"
updated: "2026-11-17 12:20:05"
---
# Game Code Adaptation

- Adapt the platform-specific code in the game code to HarmonyOS 5.0 or later.
- Modify the CMakeList file in the project of HarmonyOS 5.0 or later. The modification mainly involves the paths and resource replication. Copy the resource files (such as images, audio files, and fonts) in the game project to the rawfile folder in the project of HarmonyOS 5.0 or later as required.
  ```
  file(GLOB cppTestresFiles "${COCOS2DX_ROOT_PATH}/samples/Cpp/TestCpp/Resources/*")
  file(COPY ${cppTestresFiles} DESTINATION  ${res_raw_folders})
  ```
- Adjust and modify the platform-specific code in the game based on the changes of the Cocos engine.

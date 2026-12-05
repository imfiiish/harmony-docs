---
title: "Running and Debugging"
source: https://developer.huawei.com/consumer/en/doc/doccenter-games/games-universal-run-0000002255894108
fileName: games-universal-run-0000002255894108
lang: en
section: "Development and testing > Game development > Games > HarmonyOS App - Game Zone > System Adaptation of Games > System Adaptation of Games Developed Using Your Own Engine"
updated: "2026-11-17 12:20:05"
---
# Running and Debugging

1. Configure a debug signature in DevEco Studio.
2. Connect your local real device to DevEco Studio using a USB cable. For details, please refer to In USB Mode.
3. Test the game on the phone, for example, check whether the UI layout and game functions are normal. For details, please refer to Debugging Your App.
4. If any problem occurs during debugging, run the following command to export logs for fault locating and analysis:
  ```
  hdc hilog >E:\DevEcoStudioProjects\LOG\log.txt
  ```

---
title: "Third-Party SDK Code Isolation"
source: https://developer.huawei.com/consumer/en/doc/doccenter-games/games-2dx-isolate-third-library-0000002296285206
fileName: games-2dx-isolate-third-library-0000002296285206
lang: en
section: "Development and testing > Game development > Games > HarmonyOS App - Game Zone > System Adaptation of Games > System Adaptation of Games Developed Using Cocos2d-x"
updated: "2026-11-17 12:20:03"
---
# Third-Party SDK Code Isolation

Some SDKs commonly used by games cannot run on HarmonyOS 5.0 or later. Therefore, the first step for adaptation to HarmonyOS 5.0 or later is to isolate (split) SDKs and remove those that are not supported.

Based on the language, SDKs can be classified into the following types:

- C/C++ language
  - For SDKs with source code, please refer to Third-Party Library Adaptation. After compilation, the SDKs can be used normally without splitting.
  - For closed-source SDKs, contact Huawei technical support to track and promote the adaptation to HarmonyOS 5.0 or later. Isolate the code first.

- JS/TS language
  - For SDKs with source code, please refer to the development of shared packages. Convert them into HARs/HSPs for use without splitting.
  - For closed-source SDKs, contact Huawei technical support to track and promote the adaptation to HarmonyOS 5.0 or later. Isolate the code first.
- Other SDKs (Java)
  - Contact Huawei technical support to track and promote the adaptation to HarmonyOS 5.0 or later. Isolate the code first.

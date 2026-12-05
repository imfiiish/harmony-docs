---
title: "Node-API Cross-Language Calling"
source: https://developer.huawei.com/consumer/en/doc/doccenter-games/games-universal-using-napi-interaction-0000002411166425
fileName: games-universal-using-napi-interaction-0000002411166425
lang: en
section: "Development and testing > Game development > Games > HarmonyOS App - Game Zone > System Adaptation of Games > System Adaptation of Games Developed Using Your Own Engine > Core Game Module Adaptation"
updated: "2026-11-17 12:20:06"
---
# Node-API Cross-Language Calling

Developed based on the [Node-API](https://nodejs.org/docs/latest-v12.x/api/n-api.html) specifications of Node.js 12.x LTS, HarmonyOS Node-API allows interaction between ArkTS/JS and C/C++ modules. It provides a set of stable APIs that can be used on different operating systems.

Generally, ArkTS/JS is used for HarmonyOS app development. However, in compute-intensive scenarios, such as games and physical simulations, the existing C/C++ libraries are required to meet the requirements for performance and efficiency. Node-API encapsulates I/O, CPU-intensive, and OS underlying capabilities and exposes these capabilities in the form of C APIs. It uses the C/C++ module registration mechanism to mount properties and methods to ArkTS/JS objects to implement interaction between ArkTS/JS and C/C++. The main scenarios are as follows:

- The system can open rich module functionalities of the framework layer to ArkTS/JS through the module registration mechanism of Node-API, and open the C/C++ capabilities to the ArkTS/JS layer of apps.
- You can encapsulate core capabilities in C/C++ and use them with ArkTS/JS APIs to improve the execution efficiency of your app.

For more information about Node-API cross-language calling, please refer to [Using Node-API](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/using-napi-interaction-with-cpp). For more practical cases, please refer to [Passing Complex Parameters Across Languages](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cross-language-complex-param) and [Implementing Communication Between Native Child Threads and the UI Main Thread](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/native_subthread-to-uimain).

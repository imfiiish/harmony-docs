---
title: "隔离三方SDK代码"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-2dx-isolate-third-library-0000002296285206
fileName: games-2dx-isolate-third-library-0000002296285206
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > HarmonyOS APP游戏专区 > 游戏的系统适配 > Cocos2d-x引擎游戏的系统适配"
updated: "2026-10-26 08:58:34"
---
# 隔离三方SDK代码

由于当前部分游戏常用的SDK不支持在HarmonyOS 5.0及以上系统上运行，因此适配HarmonyOS 5.0及以上系统的第一步是进行SDK隔离（拆分），去掉不支持的SDK。

按照语言可以分为几个类别：

- C/C++语言
  - 有源码的SDK，请参考三方库适配，编译后即可正常使用，无需拆分。
  - 闭源SDK，联系华为技术支持统一跟踪推动HarmonyOS 5.0及以上的系统的适配，代码先隔离。

- JS/TS语言
  - 有源码的SDK，请参考开发共享包，将其改造成HAR/HSP使用，无需拆分。
  - 闭源SDK，联系华为技术支持统一跟踪推动HarmonyOS 5.0及以上的系统的适配，代码先隔离。
- 其他SDK（Java）
  - 联系华为技术支持统一跟踪推动HarmonyOS 5.0及以上的系统的适配，代码先隔离。

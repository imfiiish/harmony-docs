---
title: "帧率"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-quickgame-faq-frame-rate-0000002784987085
fileName: games-quickgame-faq-frame-rate-0000002784987085
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > 小游戏（快游戏）专区 > FAQ"
updated: "2026-10-26 08:58:23"
---
# 帧率

#### 快游戏运行加载场景动态效果时出现抖动、重影、闪烁等现象，如何处理？

这类现象一般是由游戏的渲染机制导致，请设置游戏帧率为60帧，暂时不支持其他帧率。

#### 快游戏如何修改帧率？

快游戏不推荐在游戏引擎里调用其原生方法修改帧率。推荐使用华为提供的[qg.setPreferredFramesPerSecond](https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-api-quickgame-runtime-frame-0000002366156860#section15639134185411)接口修改帧率。

#### 快游戏进入游戏后出现闪屏，如何处理？

此问题一般是由帧率导致的，建议将所有场景的帧率调整为60帧。

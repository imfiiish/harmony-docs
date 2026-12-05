---
title: "PGD/OOP混合模式概述"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/pgd-hybrid-overview-0000002498501230
fileName: pgd-hybrid-overview-0000002498501230
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > HarmonyOS APP游戏专区 > 游戏性能分析与提升 > 花瓣游戏数据驱动（PGD） > PGD开发指导 > PGD/OOP混合模式"
updated: "2026-10-26 08:59:04"
---
# PGD/OOP混合模式概述

PGD混合模式用于桥接GameObject与Entity，实现游戏对象的高效复用。它负责统一管理Prefab、以及对应的Entity，支持开发者使用PGD框架对GameObject数据进行高效处理。主要涉及以下模块：

| 模块 | 说明 |
| --- | --- |
| PgdHybrid | 混合模式Prefab处理抽象基类，用于实现Prefab在世界的初始化。 |
| GoLink | PGD预制组件，用于标记和记录GameObject与Entity的桥接信息。 |

---
title: "World & Entity概述"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/pgd-world-overview-0000002489613453
fileName: pgd-world-overview-0000002489613453
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > HarmonyOS APP游戏专区 > 游戏性能分析与提升 > 花瓣游戏数据驱动（PGD） > PGD开发指导 > World & Entity"
updated: "2026-10-26 08:59:04"
---
# World & Entity概述

World是PGD ECS框架的核心容器，负责管理所有的实体、组件、系统和查询。IECSWorld类是框架的主要入口点，提供了创建、管理和查询实体的完整功能。

#### 核心特性

- 实体生命周期管理：创建、删除、激活/禁用实体。
- ID管理：实体ID分配和回收机制。
- 内存管理：动态扩容和内存优化。
- 系统管理：注册和管理游戏系统。
- 查询入口：提供实体查询功能。

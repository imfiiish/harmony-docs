---
title: "创建World"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/pgd-world-create-0000002483675325
fileName: pgd-world-create-0000002483675325
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > HarmonyOS APP游戏专区 > 游戏性能分析与提升 > 花瓣游戏数据驱动（PGD） > PGD开发指导 > World & Entity"
updated: "2026-10-26 08:59:11"
---
# 创建World

#### 创建World

```
using Pgd;

// 创建一个新的World实例
var world = new IECSWorld();
```

#### 使用World属性

```
// 获取基本统计信息
Console.WriteLine($"实体数量: {world.EntityNum}");
Console.WriteLine($"原型数量: {world.ArchetypesCount}");
Console.WriteLine($"容量: {world.Capacity}");
Console.WriteLine($"最大ID: {world.NodeMaxId}");

// ID回收控制
world.RecycleIdsActive = false; // 禁用ID回收，确保ID连续性
world.RecycleIdsActive = true;  // 启用ID回收，提高内存效率
```

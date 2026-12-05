---
title: "Inactive"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/tag-inactive-0000002475934237
fileName: tag-inactive-0000002475934237
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 花瓣游戏数据驱动（PGD） > C# > Tag"
updated: "2026-10-26 08:59:37"
---
# Inactive

| Class/Struct Info |
| --- |
| public struct Inactive : ITag 预设的标签类型，表示禁用状态，继承了ITag。 |

Sample Code

```
var world = new IECSWorld();
var entity = world.CreateEntity();
// 给实体添加Inactive标签
entity.AddTag<Inactive>();
// 直接修改实体的Active字段，内部会自动添加/移除Inactive标签
entity.Active = false; // 添加Inactive标签
entity.Active = true; // 移除Inactive标签
```

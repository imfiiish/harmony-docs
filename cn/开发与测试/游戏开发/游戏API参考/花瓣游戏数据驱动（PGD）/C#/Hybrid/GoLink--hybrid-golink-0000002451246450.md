---
title: "GoLink"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/hybrid-golink-0000002451246450
fileName: hybrid-golink-0000002451246450
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 花瓣游戏数据驱动（PGD） > C# > Hybrid"
updated: "2026-10-26 08:59:37"
---
# GoLink

| Class/Struct Info |
| --- |
| public struct GoLink : IComponent GoLink为PGD预置Component，用于在混合模式下将ECS实体与团结引擎的GameObject 建立绑定关系，缓存Transform、对象池槽位等信息。 类型定义于PGD插件包的Runtime/Hybrid/GoLink.cs。 |

#### Property Summary

| Name | Type | Description |
| --- | --- | --- |
| transform | Transform | 缓存绑定GameObject的Transform引用。 避免重复访问。 |
| gameObject | GameObject | 绑定的游戏对象实例引用。 |

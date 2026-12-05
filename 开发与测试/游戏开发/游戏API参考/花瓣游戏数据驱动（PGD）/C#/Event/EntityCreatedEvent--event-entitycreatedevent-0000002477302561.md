---
title: "EntityCreatedEvent"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/event-entitycreatedevent-0000002477302561
fileName: event-entitycreatedevent-0000002477302561
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 花瓣游戏数据驱动（PGD） > C# > Event"
updated: "2026-10-26 08:59:38"
---
# EntityCreatedEvent

| Class/Struct Info |
| --- |
| public readonly struct EntityCreatedEvent : IEvent 实体创建事件结构体，当新实体被创建时触发。 |

#### Property Summary

| Name | Type | Description |
| --- | --- | --- |
| ParentEntityId | int | 父实体ID。 其中-1表示无父实体。 |
| Entity | IEntity | 实体引用。 |
| EcsWorld | IECSWorld | ECSWorld引用。 |

Sample Code

```
// 定义实体创建事件处理器，可访问事件字段和属性
Action<EntityCreatedEvent> entityCreated = (evt) =>
{
    var parentId = evt.ParentEntityId;
    var entity = evt.Entity;
    var world = evt.EcsWorld;
};
```

---
title: "EntityDestroyedEvent"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/event-entitydestroyedevent-0000002443902500
fileName: event-entitydestroyedevent-0000002443902500
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 花瓣游戏数据驱动（PGD） > C# > Event"
updated: "2026-10-26 08:59:38"
---
# EntityDestroyedEvent

| Class/Struct Info |
| --- |
| public readonly struct EntityDestroyedEvent : IEvent 实体销毁事件结构体，当实体被销毁时触发。 |

#### Property Summary

| Name | Type | Description |
| --- | --- | --- |
| EntityId | int | 实体ID。 |
| EcsWorld | IECSWorld | ECSWorld引用。 |

Sample Code

```
// 定义实体删除事件处理器，可访问事件字段和属性
Action<EntityDestroyedEvent> entityDestroyed = (evt) =>
{
    var id = evt.EntityId;
    var world = evt.EcsWorld;
};
```

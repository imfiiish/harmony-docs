---
title: "TagChangedEvent"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/event-tagchangedevent-0000002477222365
fileName: event-tagchangedevent-0000002477222365
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 花瓣游戏数据驱动（PGD） > C# > Event"
updated: "2026-10-26 08:59:39"
---
# TagChangedEvent

| Class/Struct Info |
| --- |
| public readonly struct TagChangedEvent : IEvent 标签变化事件结构体，当实体的标签被添加或移除时触发。 |

#### Property Summary

| Name | Type | Description |
| --- | --- | --- |
| ChangeType | TagChangeType | 变化类型。 |
| EntityId | int | 实体ID。 |
| Tags | ITags | 标签类型集合。 |
| EcsWorld | IECSWorld | ECSWorld引用。 |

Sample Code

```
// 定义标签变更事件处理器，可访问事件字段和属性
Action<EntityDestroyedEvent> entityDestroyed = (evt) =>
{
    var changeType = evt.ChangeType;
    var id = evt.EntityId;
    var changeTags = evt.Tags;
    var world = evt.EcsWorld;
};
```

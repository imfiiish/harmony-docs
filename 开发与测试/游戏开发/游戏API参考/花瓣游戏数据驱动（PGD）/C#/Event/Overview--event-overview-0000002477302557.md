---
title: "Overview"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/event-overview-0000002477302557
fileName: event-overview-0000002477302557
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 花瓣游戏数据驱动（PGD） > C# > Event"
updated: "2026-10-26 08:59:36"
---
# Overview

#### Class/Struct Summary

| Class/Struct | Description |
| --- | --- |
| [ComponentChangedEvent](https://developer.huawei.com/consumer/cn/doc/doccenter-games/event-componentchangedevent-0000002443742608) | 组件变化事件结构体。 |
| [EntityCreatedEvent](https://developer.huawei.com/consumer/cn/doc/doccenter-games/event-entitycreatedevent-0000002477302561) | 实体创建事件结构体。 |
| [EntityDestroyedEvent](https://developer.huawei.com/consumer/cn/doc/doccenter-games/event-entitydestroyedevent-0000002443902500) | 实体销毁事件结构体。 |
| [TagChangedEvent](https://developer.huawei.com/consumer/cn/doc/doccenter-games/event-tagchangedevent-0000002477222365) | 标签变化事件结构体。 |
| [ChildEntityChangedEvent](https://developer.huawei.com/consumer/cn/doc/doccenter-games/event-childentitychangedevent-0000002443742616) | 子实体变化事件结构体。 |
| [SystemChangedEvent](https://developer.huawei.com/consumer/cn/doc/doccenter-games/event-systemchangedevent-0000002477302565) | 系统变化事件结构体。 |

#### Enum Summary

| Enum info |
| --- |
| public enum [ComponentChangeType](#section9707941992) 事件枚举值，用于描述组件变更事件的种类。 |
| public enum [TagChangeType](#section11803752298) 事件枚举值，用于描述标签变更事件的种类。 |
| public enum [ChildEntityChangeType](#section6762133161311) 事件枚举值，用于描述子实体变更事件的种类。 |
| public enum [SystemChangeType](#section1076383313132) 事件枚举值，用于描述系统变更事件的种类。 |

#### Enum Value Summary

#### ComponentChangeType

| Enum Value | Description |
| --- | --- |
| Add | 组件添加。 |
| Remove | 组件移除。 |
| Update | 组件更新。 |

#### TagChangeType

| Enum Value | Description |
| --- | --- |
| Add | 标签添加。 |
| Remove | 标签移除。 |

#### ChildEntityChangeType

| Enum Value | Description |
| --- | --- |
| Add | 子实体添加。 |
| Remove | 子实体移除。 |
| Insert | 子实体插入。 |

#### SystemChangeType

| Enum Value | Description |
| --- | --- |
| Add | 系统添加。 |
| Remove | 系统移除。 |
| Update | 系统更新。 |
| Move | 系统移动。 |

#### Interface Summary

| Interface | Description |
| --- | --- |
| IEvent | 事件标记接口，所有事件类型需实现此接口。 |

Sample Code

```
// 实现自定义事件
public struct MyEvent : IEvent
{
    public string name;
}
```

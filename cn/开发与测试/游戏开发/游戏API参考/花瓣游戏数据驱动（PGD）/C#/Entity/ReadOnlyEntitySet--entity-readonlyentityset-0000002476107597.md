---
title: "ReadOnlyEntitySet"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/entity-readonlyentityset-0000002476107597
fileName: entity-readonlyentityset-0000002476107597
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 花瓣游戏数据驱动（PGD） > C# > Entity"
updated: "2026-10-26 08:59:40"
---
# ReadOnlyEntitySet

| Class/Struct Info |
| --- |
| public readonly struct ReadOnlyEntitySet : IReadOnlyList<IEntity> 高性能实体访问的只读结构体，提供高效的实体访问和遍历，继承了IReadOnlyList<IEntity>。 主要用于Archetype批量创建实体和Lookup模块中，无法主动创建。 |

#### Property Summary

| Name | Type | Description |
| --- | --- | --- |
| Count | int | 实体数量。 |
| EcsWorld | IECSWorld | 世界。 |
| Ids | ReadOnlySpan<int> | 实体标识的只读内存。 |

Sample Code

```
var world = new IECSWorld();
var archetype = world.GetCreateArchetype(IComponents.Get<PgdPosition>());
// 批量创建3个实体，以ReadOnlyEntitySet结构返回
var entitySetRO = archetype.CreateEntities(3);
entitySetRO.Count; // 3
entitySetRO.EcsWorld; // 等于world
entitySetRO.Ids[0]; // 1
```

#### Method Summary

| Qualifier and Type | Method Name and Description |
| --- | --- |
| IEntity | [this[int index]](#section1031617010220) 索引访问方法。 |
| string | [ToString](#section3177163125610)() 将该实体列表详细信息以字符串形式返回。 |
| EntityEnumerator | [GetEnumerator](#section2069912375619)() 获取实体枚举器，用于遍历这组实体，foreach自动调用。 |

#### Methods

#### this[int index]

| Method |
| --- |
| IEntity this[int index] 索引访问方法。 |

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| index | int | 索引。 |

**Return**

| Type | Description |
| --- | --- |
| IEntity | 返回索引位置对应的实体。 |

**Sample Code**

```
var world = new IECSWorld();
var archetype = world.GetCreateArchetype(IComponents.Get<PgdPosition>());
// 批量创建3个实体，以ReadOnlyEntitySet结构返回
var entitySetRO = archetype.CreateEntities(3);
// 索引方法，返回ReadOnlyEntitySet中第0索引位置的实体
var entity = entitySetRo[0];
```

#### ToString

| Method |
| --- |
| string ToString() 将该实体列表详细信息以字符串形式返回。 |

**Return**

| Type | Description |
| --- | --- |
| string | 实体列表详细信息。 |

**Sample Code**

```
var world = new IECSWorld();
var archetype = world.GetCreateArchetype(IComponents.Get<PgdPosition>());
// 批量创建3个实体，以ReadOnlyEntitySet结构返回
var entitySetRO = archetype.CreateEntities(3);
// 打印ReadOnlyEntitySet信息
entitySetRO.ToString(); // "count:3, entityIds: [ 1, 2, 3 ]"
```

#### GetEnumerator

| Method |
| --- |
| EntityEnumerator GetEnumerator() 获取实体枚举器，用于遍历这组实体，foreach自动调用。 |

**Return**

| Type | Description |
| --- | --- |
| EntityEnumerator | 实体枚举器。 |

**Sample Code**

```
var world = new IECSWorld();
var archetype = world.GetCreateArchetype(IComponents.Get<PgdPosition>());
// 批量创建3个实体，以ReadOnlyEntitySet结构返回
var entitySetRO = archetype.CreateEntities(3);
// foreach自动调用GetEnumerator()，遍历集合中所有实体
foreach(var e in entitySetRO)
{
    /* 遍历实体 */
}
```

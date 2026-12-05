---
title: "ChildEntitySet"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/entity-childentityset-0000002476107593
fileName: entity-childentityset-0000002476107593
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 花瓣游戏数据驱动（PGD） > C# > Entity"
updated: "2026-10-26 08:59:39"
---
# ChildEntitySet

| Class/Struct Info |
| --- |
| public readonly struct ChildEntitySet : IEnumerable<IEntity> 只读结构体。 继承了IEnumerable<IEntity>。 |

#### Property Summary

| Name | Type | Description |
| --- | --- | --- |
| Count | int | 子实体数量。 |
| Ids | ReadOnlySpan<int> | 子实体标识的只读内存。 |

Sample Code

```
var world = new IECSWorld();
var entity = world.CreateEntity(1);
entity.AddChild(world.CreateEntity(2));
// ChildEntitySet是实体存储其子实体信息的结构体之一
var childSet = entity.Children;
childSet.Count; // 子实体数量，此处为1
childSet.Ids[0]; // 子实体Id数组，此处为2
```

#### Method Summary

| Qualifier and Type | Method Name and Description |
| --- | --- |
| IEntity | [this[int index]](#section1031617010220) 子实体索引访问方法。 |
| string | [ToString](#section42774820103)() 将子实体数量以字符串形式返回。 |
| void | [ToArray](#section1316320496106)(IEntity[] array) 将子实体以IEntity数组形式返回。 |
| ChildEntitiesEnumerator | [GetEnumerator](#section19673494101)() 获取子实体枚举器，用于遍历这组子实体，foreach自动调用。 |

#### Methods

#### this[int index]

| Method |
| --- |
| IEntity this[int index] 子实体索引访问方法。 |

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| index | int | 子实体索引。 |

**Return**

| Type | Description |
| --- | --- |
| IEntity | 返回索引位置对应的子实体。 |

**Sample Code**

```
var world = new IECSWorld();
var entity = world.CreateEntity(1);
entity.AddChild(world.CreateEntity(2));
// 索引方法
var childSet = entity.Children;
childSet[0]; // 2
```

#### ToString

| Method |
| --- |
| string ToString() 将子实体数量以字符串形式返回。 |

**Return**

| Type | Description |
| --- | --- |
| string | 子实体数量。 |

**Sample Code**

```
var world = new IECSWorld();
var entity = world.CreateEntity(1);
entity.AddChild(world.CreateEntity(2));
// 打印子实体数量
var childSet = entity.Children;
childSet.ToString(); // "ChildEntityCount: 1"
```

#### ToArray

| Method |
| --- |
| void ToArray(IEntity[] array) 将子实体以IEntity数组形式返回。 |

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| array | IEntity[] | 接收子实体的数组。 |

**Sample Code**

```
var world = new IECSWorld();
var entity = world.CreateEntity(1);
entity.AddChild(world.CreateEntity(2));
// 返回子实体数组
IEntity[] childArray; // 此时为空数组
entity.Children.ToArray(childArray); // 此时childArray包含id为2的实体
```

#### GetEnumerator

| Method |
| --- |
| ChildEntitiesEnumerator GetEnumerator() 获取子实体枚举器，用于遍历这组子实体，foreach自动调用。 |

**Return**

| Type | Description |
| --- | --- |
| ChildEntitiesEnumerator | 子实体枚举器。 |

**Sample Code**

```
var world = new IECSWorld();
var entity = world.CreateEntity(1);
entity.AddChild(world.CreateEntity(2));
// foreach自动调用GetEnumerator()，遍历子实体
foreach(var child in entity.Children)
{
    /*操作子实体*/
}
```

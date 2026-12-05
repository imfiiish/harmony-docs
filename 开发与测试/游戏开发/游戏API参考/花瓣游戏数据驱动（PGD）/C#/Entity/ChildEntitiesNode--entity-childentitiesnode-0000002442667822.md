---
title: "ChildEntitiesNode"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/entity-childentitiesnode-0000002442667822
fileName: entity-childentitiesnode-0000002442667822
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 花瓣游戏数据驱动（PGD） > C# > Entity"
updated: "2026-10-26 08:59:39"
---
# ChildEntitiesNode

| Class/Struct Info |
| --- |
| public struct ChildEntitiesNode : IComponent 预设的组件，继承了IComponent，用于管理一个实体的所有子实体。在首次添加子实体时，会自动添加该组件。 |

#### Property Summary

| Name | Type | Description |
| --- | --- | --- |
| ChildrenCount | int | 子实体数量。 |

Sample Code

```
var world = new IECSWorld();
var entity = world.CreateEntity(1);
// 首次添加子实体时，会自动给父实体添加ChildEntitiesNode组件
entity.AddChild(world.CreateEntity(2));
// 检查子实体数量
entity.GetComponent<ChildEntitiesNode>().ChildrenNum; // 1
```

#### Method Summary

| Qualifier and Type | Method Name and Description |
| --- | --- |
| ChildEntitySet | [GetAllChildren](#section1031617010220)(IECSWorld world) 获取该组件管理的所有子实体。 |
| ReadOnlySpan<int> | [GetAllIds](#section18753225122012)(IECSWorld world) 获取该组件管理的所有子实体的标识。 |
| string | [ToString](#section6738162632017)() 将子实体数量以字符串形式返回。 |

#### Methods

#### GetAllChildren

| Method |
| --- |
| ChildEntitySet GetAllChildren(IECSWorld world) 获取该组件管理的所有子实体。 |

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| world | IECSWorld | 世界。 |

**Return**

| Type | Description |
| --- | --- |
| ChildEntitySet | 返回子实体集合。 |

**Sample Code**

```
var world = new IECSWorld();
var entity = world.CreateEntity(1);
// 首次添加子实体时，会自动给父实体添加ChildEntitiesNode组件
entity.AddChild(world.CreateEntity(2));
// 返回子实体集合
ChildEntitySet childSet = entity.GetComponent<ChildEntitiesNode>().GetAllChildren(world);
```

#### GetAllIds

| Method |
| --- |
| ReadOnlySpan<int> GetAllIds(IECSWorld world) 获取该组件管理的所有子实体的标识。 |

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| world | IECSWorld | 世界。 |

**Return**

| Type | Description |
| --- | --- |
| ReadOnlySpan<int> | 返回子实体标识的只读内存空间。 |

**Sample Code**

```
var world = new IECSWorld();
var entity = world.CreateEntity(1);
// 首次添加子实体时，会自动给父实体添加ChildEntitiesNode组件
entity.AddChild(world.CreateEntity(2));
// 获取所有子实体Id
var childIds = entity.GetComponent<ChildEntitiesNode>().GetAllIds(world);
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
entity.GetComponent<ChildEntitiesNode>().ToString(); // "ChildEntityCount: 1"
```

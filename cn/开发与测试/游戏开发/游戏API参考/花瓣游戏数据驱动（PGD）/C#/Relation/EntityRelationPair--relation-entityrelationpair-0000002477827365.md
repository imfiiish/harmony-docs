---
title: "EntityRelationPair"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/relation-entityrelationpair-0000002477827365
fileName: relation-entityrelationpair-0000002477827365
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 花瓣游戏数据驱动（PGD） > C# > Relation"
updated: "2026-10-26 08:59:39"
---
# EntityRelationPair

| Class/Struct Info |
| --- |
| public class EntityRelationPair : RelationPair<int> 实体与实体关系的关系对，实体ID之间的对应关系。 通常通过[GetBeRelatedLinks<TR>](https://developer.huawei.com/consumer/cn/doc/doccenter-games/relation-relationmanager-0000002477907545#section1523520210348)结构获取关系结果集使用。 |

#### Constructor Summary

| Constructor Name And Description |
| --- |
| [EntityRelationPair](#section6236112513117)(int entityId, int targetId) 构造类似A --> B的关系对。 例如：小明拥有苹果。使用关系对表示为： 小明 -has-> 苹果。 |
| [EntityRelationPair](#section142894715257)(int entityId, int targetId, object targetObject) 构造类似A --> B(V)的关系对。 例如：小明拥有5苹果。使用关系对表示为： 小明 -has-> 苹果(5)。 |

#### Property Summary

| Name | Type | Description |
| --- | --- | --- |
| EntityId | int | 表示关系对中的A的id。 |
| RelationTarget | int | 表示关系对中的B的id。 |
| TargetObject | object | 表示关系中的值V。 |

#### Method Summary

| Qualifier and Type | Method Name and Description |
| --- | --- |
| string | [ToString](#section1031617010220)() 将当前关系对的信息以字符串形式返回。 |

#### Constructors

#### EntityRelationPair

| Constructor Name And Description |
| --- |
| void EntityRelationPair(int entityId, int targetId) 构造类似A -> B的关系对。 |

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| entityId | int | 表示关系对中的A的id。 |
| targetId | int | 表示关系对中的B的id。 |

#### EntityRelationPair

| Constructor Name And Description |
| --- |
| void EntityRelationPair(int entityId, int targetId, object targetObject) 构造类似A --> B(V)的关系对。 |

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| entityId | int | 表示关系对中的A的id。 |
| targetId | int | 表示关系对中的B的id。 |
| targetObject | object | 表示关系中的值V。 |

#### Methods

#### ToString

| Method |
| --- |
| string ToString() 将当前关系对的信息以字符串形式返回。 |

**Return**

| Type | Description |
| --- | --- |
| string | 当前关系对的信息。 |

**Sample Code**

```
var world   = new IECSWorld();
var entity1  = world.CreateEntity(1);
var entity2  = world.CreateEntity(2);
var entity10 = world.CreateEntity(10);
entity1.AddRelation(new AttackRelation{ target = entity10 }, out _);
entity2.AddRelation(new AttackRelation{ target = entity10 }, out _);

List<EntityRelationPair> entity10RelationPairs = entity10.GetBeRelatedLinks<AttackRelation>();
AreEqual("{ ( 1 -> 10 ), ( 2 -> 10 ) }", CollectionToString.ToString(entity10RelationPairs));
```

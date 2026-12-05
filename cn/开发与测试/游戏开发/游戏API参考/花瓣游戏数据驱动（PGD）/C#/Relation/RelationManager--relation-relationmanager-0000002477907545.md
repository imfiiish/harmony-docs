---
title: "RelationManager"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/relation-relationmanager-0000002477907545
fileName: relation-relationmanager-0000002477907545
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 花瓣游戏数据驱动（PGD） > C# > Relation"
updated: "2026-10-26 08:59:39"
---
# RelationManager

| Class/Struct Info |
| --- |
| public static class RelationManager 关系操作的主要管理类，其中的操作接口都已拓展到了IEntity上，可通过IEntity直接使用。 |

在RelationManager中使用到如下两个泛型：

- TR：表示关系泛型。通过实现IGenericRelation<TGenericKey>和IEntityRelation接口自定义的关系均可使用。
- TK：表示关系对象泛型。无特殊指定。

使用关系对表示为：entity -TR-> TK。

#### Method Summary

| Qualifier and Type | Method Name and Description |
| --- | --- |
| bool | [AddRelation<TR>](#section1031617010220)(this IEntity entity, in TR relation, out RelationOptionsEnum option) 添加或修改关系，如关系不存在则添加，如关系已存在则修改原来关系。 |
| bool | [RemoveRelation<TR, TK>](#section21281518103416)(this IEntity entity, TK key) 删除关系，移除TR关系中目标为key的关系。 |
| bool | [RemoveRelation<TR>](#section16721718133414)(this IEntity entity, IEntity target) 删除关系，移除TR关系中目标为target的关系。 |
| ref TR | [GetRelation<TR, TK>](#section152361619133410)(this IEntity entity, TK key) 获取关系，关系TR中目标为key的关系。 |
| bool | [TryGetRelation<TR, TK>](#section8747171983411)(this IEntity entity, TK key, out TR value) 获取关系，关系TR值为Key的关系。 |
| RelationCollection<TR> | [GetRelations<TR>](#section1426882012341)(this IEntity entity) 获取所有TR关系集合。 |
| int | [GetRelationsCount<TR>](#section1076815206346)(this IEntity entity) 获取所有TR关系数量。 |
| List<EntityRelationPair> | [GetBeRelatedLinks<TR>](#section1523520210348)(this IEntity target) 获取以target为目标的TR关系对列表。 |
| bool | [HasRelationType<TR>](#section19756182133411)(this IEntity entity) 判断是否存在TR关系。 |
| bool | [HasBeRelatedLinkType<TR>](#section13288322103420)(this IEntity entity) 判断是否存在被动的TR关系。 |

#### Methods

#### AddRelation<TR>

| Method |
| --- |
| bool AddRelation<TR>(this IEntity entity, in TR relation, out RelationOptionsEnum option) 添加或修改关系，如关系不存在则添加，如关系已存在则修改原来关系。 TR为IRelation。 例如：A -R-> B（V1）添加关系，A -R-> B（V2）覆盖关系，关系中值V1被V2覆盖。 |

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| entity | IEntity | entity，表示该函数作为entity的拓展。 |
| relation | TR | 关系实体。 实现自IGenericRelation<TGenericKey>和IEntityRelation接口。 |
| option | [RelationOptionsEnum](https://developer.huawei.com/consumer/cn/doc/doccenter-games/relation-overview-0000002477827333#section9707941992) | 返回参数。 表示操作类型。 |

**Return**

| Type | Description |
| --- | --- |
| bool | true：表示添加关系成功。false：表示添加关系失败。 |

**Sample Code**

```
var world = new IECSWorld();
var entity1 = world.CreateEntity(1);
var entity2 = world.CreateEntity(2);
var target1 = world.CreateEntity(10);
entity.AddRelation(new AttackRelation { target = target1, attackDamage = 10 }, out RelationOptionsEnum option); // option=Add
entity.AddRelation(new AttackRelation { target = target1, attackDamage = 15 }, out option); // option=Modify
```

#### RemoveRelation<TR, TK>

| Method |
| --- |
| bool RemoveRelation<TR, TK>(this IEntity entity, TK key) 删除关系，移除TR关系中目标为key的关系。 TR为IEntityRelation。 |

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| entity | IEntity | entity，表示该函数作为entity的拓展。 |
| key | TR | 泛型参数，关系目标。 |

**Return**

| Type | Description |
| --- | --- |
| bool | true：表示删除关系成功。false：表示删除关系失败。 |

**Sample Code**

```
var world = new IECSWorld();
var entity1 = world.CreateEntity();
entity1.AddRelation(new IntRelation { value = 1 }, out _);
entity1.AddRelation(new IntRelation { value = 2 }, out _);
entity1.RemoveRelation<IntRelation, int>(1);
AreEqual("{ 2 }", entity1.GetRelations<IntRelation>().ToString());
```

#### RemoveRelation<TR>

| Method |
| --- |
| bool RemoveRelation<TR>(this IEntity entity, IEntity target) 删除关系，移除TR关系中目标为target的关系。 TR为IEntityRelation。 |

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| entity | IEntity | entity，表示该函数作为entity的拓展。 |
| target | IEntity | 关系目标。 |

**Return**

| Type | Description |
| --- | --- |
| bool | true：表示删除关系成功。false：表示删除关系失败。 |

**Sample Code**

```
var world   = new IECSWorld();
var entity1  = world.CreateEntity(1);
var target1 = world.CreateEntity(10);
entity1.AddRelation(new AttackRelation{ target = target1, attackDamage = 10 }, out _);
entity1.RemoveRelation<AttackRelation>(target1);
```

#### GetRelation<TR, TK>

| Method |
| --- |
| ref TR GetRelation<TR, TK>(this IEntity entity, TK key) 获取关系，关系TR中目标为key的关系。 TR为IGenericRelation<TK>。 |

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| entity | IEntity | entity，表示该函数作为entity的拓展。 |
| key | TK | 泛型参数，关系目标。 |

**Return**

| Type | Description |
| --- | --- |
| ref TR | TR泛型实例的引用。 |

**Sample Code**

```
var world = new IECSWorld();
var target1 = world.CreateEntity();
var target2 = world.CreateEntity();
var entity = world.CreateEntity();
entity.AddRelation(new AttackRelation { target = target1, attackDamage = 10 }, out _);
entity.AddRelation(new AttackRelation { target = target2, attackDamage = 20 }, out _);

AreEqual(10, entity.GetRelation<AttackRelation, IEntity>(target1).attackDamage);
AreEqual(20, entity.GetRelation<AttackRelation, IEntity>(target2).attackDamage);
```

#### TryGetRelation<TR, TK>

| Method |
| --- |
| bool TryGetRelation<TR, TK>(this IEntity entity, TK key, out TR value) 获取关系，关系TR中目标为key的关系。 TR为IGenericRelation<TK>。 |

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| entity | IEntity | entity，表示该函数作为entity的拓展。 |
| key | TK | 泛型参数，关系目标。 |
| value | TR | 泛型参数，关系实例。 |

**Return**

| Type | Description |
| --- | --- |
| bool | true：表示获取关系成功。false：表示获取关系失败。 |

**Sample Code**

```
var world = new IECSWorld();
var target1 = world.CreateEntity();
var target2 = world.CreateEntity();
var entity = world.CreateEntity();
entity.AddRelation(new AttackRelation { target = target1, attackDamage = 10 }, out _);
entity.AddRelation(new AttackRelation { target = target2, attackDamage = 20 }, out _);

if (entity.TryGetRelation<AttackRelation, IEntity>(target1, out AttackRelation r1))
{
    AreEqual(10, r1.attackDamage);
}

if (entity.TryGetRelation<AttackRelation, IEntity>(target2, out AttackRelation r2))
{
    AreEqual(20, r2.attackDamage);
}
```

#### GetRelations<TR>

| Method |
| --- |
| RelationCollection<TR> GetRelations<TR>(this IEntity entity) 获取所有TR关系集合。 TR为IRelation。 |

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| entity | IEntity | entity，表示该函数作为entity的拓展。 |

**Return**

| Type | Description |
| --- | --- |
| [RelationCollection<TR>](https://developer.huawei.com/consumer/cn/doc/doccenter-games/relation-relationcollection-0000002444547484) | 关系集合。 |

**Sample Code**

```
var world = new IECSWorld();
var target1 = world.CreateEntity();
var target2 = world.CreateEntity();
var entity = world.CreateEntity();
entity.AddRelation(new AttackRelation { target = target1, attackDamage = 10 }, out _);
entity.AddRelation(new AttackRelation { target = target2, attackDamage = 20 }, out _);

RelationCollection<AttackRelation> relationCollection = entity.GetRelations<AttackRelation>();
foreach (AttackRelation relation in relationCollection)
{
    if (relation.target.Equals(target1))
    {
        AreEqual(10, relation.attackDamage);
    }

    if (relation.target.Equals(target2))
    {
        AreEqual(20, relation.attackDamage);
    }
}
```

#### GetRelationsCount<TR>

| Method |
| --- |
| int GetRelationsCount<TR>(this IEntity entity) 获取所有TR关系数量。 TR为IRelation。 |

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| entity | IEntity | entity，表示该函数作为entity的拓展。 |

**Return**

| Type | Description |
| --- | --- |
| int | 关系数量。 |

**Sample Code**

```
var world = new IECSWorld();
var target1 = world.CreateEntity();
var target2 = world.CreateEntity();
var entity = world.CreateEntity();
entity.AddRelation(new AttackRelation { target = target1, attackDamage = 10 }, out _);
entity.AddRelation(new AttackRelation { target = target2, attackDamage = 20 }, out _);

entity.AddRelation(new IntRelation{ value = 1 }, out _);
entity.AddRelation(new IntRelation{ value = 2 }, out _);
entity.AddRelation(new IntRelation{ value = 3 }, out _);
AreEqual(2, entity.GetRelationsCount<AttackRelation>());
AreEqual(3, entity.GetRelationsCount<IntRelation>());
```

#### GetBeRelatedLinks<TR>

| Method |
| --- |
| List<EntityRelationPair> GetBeRelatedLinks<TR>(this IEntity target) 获取以target为目标的TR关系对列表。 TR为IRelation。 |

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| entity | IEntity | entity，表示该函数作为entity的拓展。 |

**Return**

| Type | Description |
| --- | --- |
| List<EntityRelationPair> | [EntityRelationPair](https://developer.huawei.com/consumer/cn/doc/doccenter-games/relation-entityrelationpair-0000002477827365)为关系对结构体，返回的是关系对的list集合。 |

**Sample Code**

```
var world = new IECSWorld();
var target = world.CreateEntity();
var entity1 = world.CreateEntity();
var entity2 = world.CreateEntity();
entity1.AddRelation(new AttackRelation { target = target, attackDamage = 10 }, out _);
entity2.AddRelation(new AttackRelation { target = target, attackDamage = 20 }, out _);

List<EntityRelationPair> entityRelationPairs = target.GetBeRelatedLinks<AttackRelation>();
foreach (EntityRelationPair pair in entityRelationPairs)
{
    if (pair.EntityId == entity1.Id)
    {
        AreEqual("( 2 -> 1 )", pair.ToString());    
    }
    if (pair.EntityId == entity2.Id)
    {
        AreEqual("( 3 -> 1 )", pair.ToString());
    }
}
```

#### HasRelationType<TR>

| Method |
| --- |
| bool HasRelationType<TR>(this IEntity entity) 判断是否存在TR关系。 TR为IRelation。 |

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| entity | IEntity | entity，表示该函数作为entity的拓展。 |

**Return**

| Type | Description |
| --- | --- |
| bool | true：表示存在关系。false：表示不存在关系。 |

**Sample Code**

```
var world = new IECSWorld();
var target1 = world.CreateEntity();
var entity = world.CreateEntity();
var entity1 = world.CreateEntity();
entity.AddRelation(new AttackRelation { target = target1, attackDamage = 10 }, out _);
entity1.AddRelation(new AttackRelation { target = target1, attackDamage = 10 }, out _);

IsTrue(entity.HasRelationType<AttackRelation>());
IsTrue(entity1.HasRelationType<AttackRelation>());
IsFalse(target1.HasRelationType<AttackRelation>()); // 关系只是单向的，entity->target1
target1.AddRelation(new AttackRelation() { target = entity, attackDamage = 5 }, out _); // 建立target1->entity
IsTrue(target1.HasRelationType<AttackRelation>());
```

#### HasBeRelatedLinkType<TR>

| Method |
| --- |
| bool HasBeRelatedLinkType<TR>(this IEntity entity) 判断是否存在被动的TR关系。例如A -R-> B（V）表示B存在被动关系。 TR为IEntityRelation。 例如：A -R-> B（V）表示B存在被动关系。 |

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| entity | IEntity | entity，表示该函数作为entity的拓展。 |

**Return**

| Type | Description |
| --- | --- |
| bool | true：表示存在被动关系。false：表示不存在被动关系。 |

**Sample Code**

```
var world = new IECSWorld();
var target1 = world.CreateEntity();
var entity = world.CreateEntity();
var entity1 = world.CreateEntity();
entity.AddRelation(new AttackRelation { target = target1, attackDamage = 10 }, out _);
entity1.AddRelation(new AttackRelation { target = target1, attackDamage = 10 }, out _);

IsTrue(target1.HasBeRelatedLinkType<AttackRelation>());
```

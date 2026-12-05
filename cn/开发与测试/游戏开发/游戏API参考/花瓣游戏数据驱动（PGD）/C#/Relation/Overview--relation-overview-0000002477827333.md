---
title: "Overview"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/relation-overview-0000002477827333
fileName: relation-overview-0000002477827333
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 花瓣游戏数据驱动（PGD） > C# > Relation"
updated: "2026-10-26 08:59:36"
---
# Overview

#### Class/Struct Summary

| Class/Struct | Description |
| --- | --- |
| [RelationCollection<TR>](https://developer.huawei.com/consumer/cn/doc/doccenter-games/relation-relationcollection-0000002444547484) | 关系集合，用于表示某一类关系的合集。 |
| [EntityRelationPair](https://developer.huawei.com/consumer/cn/doc/doccenter-games/relation-entityrelationpair-0000002477827365) | 实体与实体关系的关系对，实体ID之间的对应关系。 |
| [RelationManager](https://developer.huawei.com/consumer/cn/doc/doccenter-games/relation-relationmanager-0000002477907545) | 关系操作管理类，关系相关操作函数统一在这个类中进行管理。 |

#### Interface Summary

| Interface | Description |
| --- | --- |
| [IGenericRelation<TGenericKey>](https://developer.huawei.com/consumer/cn/doc/doccenter-games/relation-igenericrelation-0000002478677973) | 通用的关系接口，可以用于表示实体与非实体之间的关系。 |
| [IEntityRelation](https://developer.huawei.com/consumer/cn/doc/doccenter-games/relation-ientityrelation-0000002493509588) | 该接口继承自IGenericRelation，TGenericKey泛型为IEntity，可以用于表示实体与实体之间的关系。 |

#### Enum Summary

| Enum info |
| --- |
| public enum [RelationOptionsEnum](#section9707941992) 关系枚举值，用于描述关系操作的类型。 |

#### Enum Value Summary

#### RelationOptionsEnum

| Enum Value | Description |
| --- | --- |
| Add | 表示添加关系操作。 |
| Modify | 表示修改关系操作。 |
| Null | 操作失败时，操作类型会是Null。 |

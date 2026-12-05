---
title: "IEntityRelation"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/relation-ientityrelation-0000002493509588
fileName: relation-ientityrelation-0000002493509588
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 花瓣游戏数据驱动（PGD） > C# > Relation"
updated: "2026-10-26 08:59:38"
---
# IEntityRelation

| Class/Struct Info |
| --- |
| public interface IEntityRelation : IGenericRelation<IEntity>{} 通用的关系接口，通过实现该接口来表示实体与实体之间的关系。 该接口继承自IGenericRelation，通过实现该接口定义的关系，对应的关系目标只能是实体。 |

**Sample Code**

```
public struct AttackRelation : IEntityRelation
{
    public int attackDamage;
    public IEntity target;
    public IEntity GetGenericKey() => target;
    public override string ToString() => target.Id.ToString();
}
```

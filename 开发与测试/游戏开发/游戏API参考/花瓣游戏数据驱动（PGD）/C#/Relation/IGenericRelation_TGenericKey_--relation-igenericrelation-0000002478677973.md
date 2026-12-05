---
title: "IGenericRelation<TGenericKey>"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/relation-igenericrelation-0000002478677973
fileName: relation-igenericrelation-0000002478677973
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 花瓣游戏数据驱动（PGD） > C# > Relation"
updated: "2026-10-26 08:59:37"
---
# IGenericRelation<TGenericKey>

| Class/Struct Info |
| --- |
| public interface IGenericRelation<out TGenericKey> : IRelation 通用关系接口，通过实现该接口来表示实体与非实体之间的关系。 TGenericKey泛型表示关系目标类型。 |

#### Method Summary

| Qualifier and Type | Method Name and Description |
| --- | --- |
| TGenericKey | [GetGenericKey](#section18929961021)() 接口方法，需开发者自行实现。 抽象函数，通过该接口获取关系目标。 |

#### Methods

#### GetGenericKey

| Method |
| --- |
| TGenericKey GetGenericKey() 接口方法，需开发者自行实现。 抽象函数，通过该接口获取关系目标。 |

**Return**

| Type | Description |
| --- | --- |
| TGenericKey | 关系目标，泛型表示。 |

**Sample Code**

```
public struct IntRelation : IGenericRelation<int>
{
    public int value;
    public int GetGenericKey() => value;
    public override string ToString() => value.ToString();
}
```

---
title: "IQuery"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/query-iquery-0000002443418548
fileName: query-iquery-0000002443418548
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 花瓣游戏数据驱动（PGD） > C# > Query"
updated: "2026-10-26 08:59:37"
---
# IQuery

| Class/Struct Info |
| --- |
| public class IQuery 查询核心类，包括查询基础功能和泛型实现。 |

#### Property Summary

| Name | Type | Description |
| --- | --- | --- |
| EntityCount | int | 查询匹配的实体数量。 |
| ChunkCount | int | 查询匹配的原型数量。 |
| Archetypes | ReadOnlySpan<Archetype> | 查询匹配的原型集合。 |
| World | IECSWorld | 世界。 |
| Entities | QueryEntities | 查询实体结果。 |
| Components | IComponents | 查询的组件类型条件。 |
| lockEnabled | bool | 检查结构性变更标志。 |
| Filter | QueryFilter | 查询过滤器。 |
| IsSharedQuery | bool | 共享组件查询标志。 |

#### Method Summary

| Qualifier and Type | Method Name and Description |
| --- | --- |
| string | [ToString](#section1031617010220)() 返回查询的组件和标签信息。 |
| IQuery | [WithAllTags](#section162171811454)(in ITags iTags) 设置查询的标签条件，查询包含所有指定标签的实体。 |
| IQuery | [WithAnyTags](#section172271142520)(in ITags iTags) 设置查询的标签条件，查询包含任意指定标签的实体。 |
| IQuery | [WithInactive](#section973819416513)() 设置查询的标签条件，允许查询未激活的实体。 |
| IQuery | [WithoutAllTags](#section61534520512)(in ITags iTags) 设置查询的标签条件，查询不包含所有指定标签类型的实体。 |
| IQuery | [WithoutAnyTags](#section17731175456)(in ITags iTags) 设置查询的标签条件，查询不包含任意指定标签类型的实体。 |
| IQuery | [WithAllComponents](#section624246759)(in IComponents components) 设置组件查询条件，查询包含所有指定组件类型的实体。 |
| IQuery | [WithAnyComponents](#section573218610510)(in IComponents components) 设置组件查询条件，查询包含任意指定组件类型的实体。 |
| IQuery | [WithoutAllComponents](#section21798712512)(in IComponents components) 设置组件查询条件，查询不包含所有指定组件类型的实体。 |
| IQuery | [WithoutAnyComponents](#section11658777514)(in IComponents components) 设置组件查询条件，查询不包含任意指定组件类型的实体。 |
| IQuery | [HasValue<TComponent, TValue>](#section818013818515)(TValue value) 设置索引组件值查询条件，查询具有指定组件值的索引组件的实体。 |
| IQuery | [ValueInRange<TComponent, TValue>](#section106511486510)(TValue min, TValue max) 设置索引组件范围查询条件，查询具有指定索引组件且组件值在指定范围内的实体。 |
| EntitySet | [ToEntitySet](#section91901591052)() 将查询匹配的实体转换成EntitySet形式。 |
| IQuery | [FreezeFilter](#section676210915512)() 冻结查询的过滤器，冻结后禁止修改查询过滤条件。 |
| bool | [IsMatch](#section183428108511)(in IComponents components, in ITags iTags) 判断查询实例与输入的组件类型和标签类型是否匹配。 |
| IQuery | [WithAllSharedComponents](#section126516383145)(in IComponents sharedComponents) 设置查询的共享组件条件，查询包含所有指定共享组件类型的实体。 |
| IQuery | [WithAnySharedComponents](#section6805213111511)(in IComponents sharedComponents) 设置查询的共享组件条件，查询包含任意指定共享组件类型的实体。 |
| IQuery | [WithoutAllSharedComponents](#section105731521510)(in IComponents sharedComponents) 设置查询的共享组件条件，查询不包含所有指定共享组件类型的实体。 |
| IQuery | [WithoutAnySharedComponents](#section451831521518)(in IComponents sharedComponents) 设置查询的共享组件条件，查询不包含任意指定共享组件类型的实体。 |

#### Methods

#### ToString

| Method |
| --- |
| string ToString() 返回查询的组件和标签信息，打印的组件和标签名字均会带命名域。 |

**Return**

| Type | Description |
| --- | --- |
| string | 返回查询的组件和标签信息。 |

**Sample Code**

```
var world = new IECSWorld();
// 创建一个Query
var query = world.Query().WithAllTags(ITags.Get<Inactive>());
// 打印Query信息，对于无泛型Query，Components为空。预设组件/标签命名域为"Pgd."，自定义组件/标签/共享组件根据实际情况而定
query.ToString(); // "Query: { Components:[], Tags:[Pgd.Inactive], SharedComponents:[]}"
```

#### WithAllTags

| Method |
| --- |
| IQuery WithAllTags(in ITags iTags) 设置查询的标签条件，查询包含所有指定标签的实体。 |

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| iTags | ITags | 标签类型集合。 |

**Return**

| Type | Description |
| --- | --- |
| IQuery | 返回设置条件的查询实例。 |

**Sample Code**

```
var world = new IECSWorld();
// 创建一个Query，并设置标签过滤条件
var query = world.Query().WithAllTags(ITags.Get<Inactive>());
```

#### WithAnyTags

| Method |
| --- |
| IQuery WithAnyTags(in ITags iTags) 设置查询的标签条件，查询包含任意指定标签的实体。 |

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| iTags | ITags | 标签类型集合。 |

**Return**

| Type | Description |
| --- | --- |
| IQuery | 返回设置条件的查询实例。 |

**Sample Code**

```
var world = new IECSWorld();
// 创建一个Query，并设置标签过滤条件
var query = world.Query().WithAnyTags(ITags.Get<Inactive>());
```

#### WithInactive

| Method |
| --- |
| IQuery WithInactive() 设置查询的标签条件，允许查询未激活的实体。 |

**Return**

| Type | Description |
| --- | --- |
| IQuery | 返回设置条件的查询实例。 |

**Sample Code**

```
var world = new IECSWorld();
// 创建一个Query，并设置Query会查询Inactive实体条件
var query = world.Query().WithInactive();
```

#### WithoutAllTags

| Method |
| --- |
| IQuery WithoutAllTags(in ITags iTags) 设置查询的标签条件，查询不包含所有指定标签类型的实体。 |

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| iTags | ITags | 标签类型集合。 |

**Return**

| Type | Description |
| --- | --- |
| IQuery | 返回设置条件的查询实例。 |

**Sample Code**

```
var world = new IECSWorld();
// 创建一个Query，并设置标签过滤条件
var query = world.Query().WithoutAllTags(ITags.Get<Inactive>());
```

#### WithoutAnyTags

| Method |
| --- |
| IQuery WithoutAnyTags(in ITags iTags) 设置查询的标签条件，查询不包含任意指定标签类型的实体。 |

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| iTags | ITags | 标签类型集合。 |

**Return**

| Type | Description |
| --- | --- |
| IQuery | 返回设置条件的查询实例。 |

**Sample Code**

```
var world = new IECSWorld();
// 创建一个Query，并设置标签过滤条件
var query = world.Query().WithoutAnyTags(ITags.Get<Inactive>());
```

#### WithAllComponents

| Method |
| --- |
| IQuery WithAllComponents(in IComponents components) 设置查询的组件条件，查询包含所有指定组件类型的实体。 |

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| components | IComponents | 组件类型集合。 |

**Return**

| Type | Description |
| --- | --- |
| IQuery | 返回设置条件的查询实例。 |

**Sample Code**

```
var world = new IECSWorld();
// 创建一个Query，并设置组件过滤条件
var query = world.Query().WithAllComponents(IComponents.Get<PgdPosition>());
```

#### WithAnyComponents

| Method |
| --- |
| IQuery WithAnyComponents(in IComponents components) 设置查询的组件条件，查询包含任意指定组件类型的实体。 |

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| components | IComponents | 组件类型集合。 |

**Return**

| Type | Description |
| --- | --- |
| IQuery | 返回设置条件的查询实例。 |

**Sample Code**

```
var world = new IECSWorld();
// 创建一个Query，并设置组件过滤条件
var query = world.Query().WithAnyComponents(IComponents.Get<PgdPosition>());
```

#### WithoutAllComponents

| Method |
| --- |
| IQuery WithoutAllComponents(in IComponents components) 设置查询的组件条件，查询不包含所有指定组件类型的实体。 |

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| components | IComponents | 组件类型集合。 |

**Return**

| Type | Description |
| --- | --- |
| IQuery | 返回设置条件的查询实例。 |

**Sample Code**

```
var world = new IECSWorld();
// 创建一个Query，并设置组件过滤条件
var query = world.Query().WithoutAllComponents(IComponents.Get<PgdPosition>());
```

#### WithoutAnyComponents

| Method |
| --- |
| IQuery WithoutAnyComponents(in IComponents components) 设置查询的组件条件，查询不包含任意指定组件类型的实体。 |

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| components | IComponents | 组件类型集合。 |

**Return**

| Type | Description |
| --- | --- |
| IQuery | 返回设置条件的查询实例。 |

**Sample Code**

```
var world = new IECSWorld();
// 创建一个Query，并设置组件过滤条件
var query = world.Query().WithoutAnyComponents(IComponents.Get<PgdPosition>());
```

#### HasValue<TComponent, TValue>

| Method |
| --- |
| IQuery HasValue<TComponent, TValue>(TValue value) 设置查询的索引组件条件，查询具有指定组件值的索引组件的实体。 TComponent为ILookup<TValue>。 |

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| value | TValue | 索引组件值。 |

**Return**

| Type | Description |
| --- | --- |
| IQuery | 返回设置条件的查询实例。 |

**Sample Code**

```
var world = new IECSWorld();
// 创建一个Query，并设置Lookup过滤条件
var query = world.Query().HasValue<LookupName, string>("test");
```

#### ValueInRange<TComponent, TValue>

| Method |
| --- |
| IQuery ValueInRange<TComponent, TValue>(TValue min, TValue max) 设置查询的索引组件条件，查询具有指定索引组件且组件值在指定范围内的实体。 TComponent为ILookup<TValue>，TValue为IComparable<TValue>。 |

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| min | TValue | 范围查找的下界。 |
| max | TValue | 范围查找的上界。 |

**Return**

| Type | Description |
| --- | --- |
| IQuery | 返回设置条件的查询实例。 |

**Sample Code**

```
var world = new IECSWorld();
// 创建一个Query，并设置Lookup过滤条件
var query = world.Query().ValueInRange<LookupInt, int>(3, 8);
```

#### ToEntitySet

| Method |
| --- |
| EntitySet ToEntitySet() 将查询匹配的实体转换成EntitySet形式。 |

**Return**

| Type | Description |
| --- | --- |
| EntitySet | 查询匹配的实体的列表。 |

**Sample Code**

```
var world = new IECSWorld();
// 创建一个Query
var query = world.Query();
// 将Query匹配的所有实体转换成EntitySet
var entitySet = query.ToEntitySet();
```

#### FreezeFilter

| Method |
| --- |
| IQuery FreezeFilter() 冻结查询的过滤器，冻结后禁止修改查询过滤条件。 |

**Return**

| Type | Description |
| --- | --- |
| IQuery | 冻结过滤器的查询实例。 |

**Sample Code**

```
var world = new IECSWorld();
// 创建一个Query，冻结过滤器，冻结后不能再修改过滤条件
var query = world.Query().FreezeFilter();
```

#### IsMatch

| Method |
| --- |
| bool IsMatch(in IComponents components, in ITags iTags, in IComponents sharedComponents = default) 判断查询实例与输入的组件类型和标签类型是否匹配。 |

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| components | IComponents | 组件类型集合。 |
| iTags | ITags | 标签类型集合。 |
| sharedComponents | IComponents | 共享组件类型集合。 默认为default。 |

**Return**

| Type | Description |
| --- | --- |
| bool | true：表示查询实例与输入的组件类型和标签类型相匹配。false：表示查询实例与输入的组件类型和标签类型不匹配。 |

**Sample Code**

```
var world = new IECSWorld();
// 创建一个Query，并设置过滤条件
var query = world.Query().WithAllTags(ITags.Get<TestTag1>()).WithoutAllTags(ITags.Get<TestTag2>());
// 判断输入条件是否满足Query的所有过滤条件
query.IsMatch(default, ITags.Get<TestTag1>()); // true
query.IsMatch(default, ITags.Get<TestTag2>()); // false
```

#### WithAllSharedComponents

| Method |
| --- |
| IQuery WithAllSharedComponents(in IComponents sharedComponents) 设置查询的共享组件条件，查询包含所有指定共享组件类型的实体。 |

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| sharedComponents | IComponents | 共享组件类型集合。 |

**Return**

| Type | Description |
| --- | --- |
| IQuery | 设置共享组件条件的查询实例。 |

**Sample Code**

```
var world = new IECSWorld();
// 创建一个Query，并设置共享组件过滤条件
var query = world.Query().WithAllSharedComponents(IComponents.GetSharedSet<SharedComponent1>());
```

#### WithAnySharedComponents

| Method |
| --- |
| IQuery WithAnySharedComponents(in IComponents sharedComponents) 设置查询的共享组件条件，查询包含任意指定共享组件类型的实体。 |

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| sharedComponents | IComponents | 共享组件类型集合。 |

**Return**

| Type | Description |
| --- | --- |
| IQuery | 设置共享组件条件的查询实例。 |

**Sample Code**

```
var world = new IECSWorld();
// 创建一个Query，并设置共享组件过滤条件
var query = world.Query().WithAnySharedComponents(IComponents.GetSharedSet<SharedComponent1>());
```

#### WithoutAllSharedComponents

| Method |
| --- |
| IQuery WithoutAllSharedComponents(in IComponents sharedComponents) 设置查询的共享组件条件，查询不包含所有指定共享组件类型的实体。 |

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| sharedComponents | IComponents | 共享组件类型集合。 |

**Return**

| Type | Description |
| --- | --- |
| IQuery | 设置共享组件条件的查询实例。 |

**Sample Code**

```
var world = new IECSWorld();
// 创建一个Query，并设置共享组件过滤条件
var query = world.Query().WithoutAllSharedComponents(IComponents.GetSharedSet<SharedComponent1>());
```

#### WithoutAnySharedComponents

| Method |
| --- |
| IQuery WithoutAnySharedComponents(in IComponents sharedComponents) 设置查询的共享组件条件，查询不包含任意指定共享组件类型的实体。 |

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| sharedComponents | IComponents | 组件类型集合。 |

**Return**

| Type | Description |
| --- | --- |
| IQuery | 设置共享组件条件的查询实例。 |

**Sample Code**

```
var world = new IECSWorld();
// 创建一个Query，并设置共享组件过滤条件
var query = world.Query().WithoutAnySharedComponents(IComponents.GetSharedSet<SharedComponent1>());
```

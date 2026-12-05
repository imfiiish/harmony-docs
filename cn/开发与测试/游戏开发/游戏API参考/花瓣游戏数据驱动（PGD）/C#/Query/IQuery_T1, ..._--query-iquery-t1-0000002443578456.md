---
title: "IQuery<T1, ...>"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/query-iquery-t1-0000002443578456
fileName: query-iquery-t1-0000002443578456
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 花瓣游戏数据驱动（PGD） > C# > Query"
updated: "2026-10-26 08:59:38"
---
# IQuery<T1, ...>

| Class/Struct Info |
| --- |
| public sealed class IQuery<T1, ...> : IQuery IQuery的泛型模板，继承了IQuery，预设查询组件的查询体，提供流式API。 T为struct，最多支持10个泛型。 |

#### Property Summary

泛型模板IQuery<T1, ...>继承自IQuery，因此泛型模板IQuery<T1, ...>拥有IQuery所有属性/字段，此处不再重复列出。

| Name | Type | Description |
| --- | --- | --- |
| ArchetypeChunk | QueryArchetypeChunk<T1> | 查询原型块。 |

Sample Code

```
var world = new IECSWorld();
// 创建一个Query，指定查询组件，在查询迭代时会返回组件值，过滤器中设置的组件、标签、共享组件不会在查询迭代时返回值
var query = world.Query<PgdPosition, PgdRotation>().WithAllTag(ITags.Get<TestTag1>());
// 使用QueryArchetypeChunk进行查询迭代
foreach(var (PgdPositionSegment, PgdRotationSegment, entities) in query.ArchetypeChunk)
{
    // PgdPositionSegment, PgdRotationSegment, entities等长，用任意一个的长度进行for循环都可以
    for (var i = 0; i < entities.Length; i++)
    {
        // 可以索引、取值直接访问并修改
        PgdPositionSegment[i].x++;
        PgdRotationSegment[i].x++;
        // entities是实体id数组，不是IEntity数组
        var id = entities[i];
    }
}
```

#### Method Summary

| Qualifier and Type | Method Name and Description |
| --- | --- |
| void | [ForEachEntity](#section1031617010220)(ForEachEntity<T1, ...> lambda) 迭代查询结果的实体并处理lambda表达式，将迭代的实体及其对应的组件数据引用传入lambda表达式。 |
| void | [ParallelForEach](#section1827485955514)(ForEachEntity<T1, ...> lambda) 迭代查询结果的实体并处理lambda表达式，将迭代的实体及其对应的组件数据引用传入lambda表达式。 |
| void | [ParallelForEach](#section1580192655715)(ForEachEntity<T1, ...> lambda，int taskCount) 迭代查询结果的实体并处理lambda表达式，将迭代的实体及其对应的组件数据引用传入lambda表达式。 |
| string | ToString() 返回查询的组件和标签信息，打印的组件和标签名字均会带命名域。 |
| IQuery<T1, ...> | [WithAllTags](#section45028216305)(in ITags iTags) 设置标签查询条件，查询包含所有指定标签的实体。 |
| IQuery<T1, ...> | [WithAnyTags](#section788592103014)(in ITags iTags) 设置标签查询条件，查询包含任意指定标签的实体。 |
| IQuery<T1, ...> | [WithInactive](#section7286173193012)() 设置标签查询条件，允许查询未激活的实体。 |
| IQuery<T1, ...> | [WithoutAllTags](#section207023343015)(in ITags iTags) 设置标签查询条件，查询不包含所有指定标签类型的实体。 |
| IQuery<T1, ...> | [WithoutAnyTags](#section311311410303)(in ITags iTags) 设置标签查询条件，查询不包含任意指定标签类型的实体。 |
| IQuery<T1, ...> | [WithAllComponents](#section145248443014)(in IComponents components) 设置组件查询条件，查询包含所有指定组件类型的实体。 |
| IQuery<T1, ...> | [WithAnyComponents](#section19888104133014)(in IComponents components) 设置组件查询条件，查询包含任意指定组件类型的实体。 |
| IQuery<T1, ...> | [WithoutAllComponents](#section9808135123013)(in IComponents components) 设置组件查询条件，查询不包含所有指定组件类型的实体。 |
| IQuery<T1, ...> | [WithoutAnyComponents](#section927919683012)(in IComponents components) 设置组件查询条件，查询不包含任意指定组件类型的实体。 |
| IQuery<T1, ...> | [HasValue<TComponent, TValue>](#section1869618611305)(TValue value) 设置索引组件值查询条件，查询具有指定组件值的索引组件的实体。 |
| IQuery<T1, ...> | [ValueInRange<TComponent, TValue>](#section71681477308)(TValue min, TValue max) 设置索引组件范围查询条件，查询具有指定索引组件且组件值在指定范围内的实体。 |
| EntitySet | ToEntitySet() 将查询匹配的实体转换成EntitySet形式。 |
| IQuery<T1, ...> | [FreezeFilter](#section15294175843912)() 冻结查询的过滤器，冻结后禁止修改查询过滤条件。 |
| bool | [IsMatch](#section1166112023616)(in IComponents components, in ITags iTags, in IComponents sharedComponents = default) 判断查询实例与输入的组件类型和标签类型是否匹配。 |
| IQuery<T1, ...> | [WithAllSharedComponents](#section147054437362)(in IComponents sharedComponents) 设置查询的共享组件条件，查询包含所有指定共享组件类型的实体。 |
| IQuery<T1, ...> | [WithAnySharedComponents](#section79911645123617)(in IComponents sharedComponents) 设置查询的共享组件条件，查询包含任意指定共享组件类型的实体。 |
| IQuery<T1, ...> | [WithoutAllSharedComponents](#section18762104613615)(in IComponents sharedComponents) 设置查询的共享组件条件，查询不包含所有指定共享组件类型的实体。 |
| IQuery<T1, ...> | [WithoutAnySharedComponents](#section192541947153619)(in IComponents sharedComponents) 设置查询的共享组件条件，查询不包含任意指定共享组件类型的实体。 |

#### Methods

#### ForEachEntity

| Method |
| --- |
| void ForEachEntity(ForEachEntity<T1, ...> lambda) 迭代查询结果的实体并处理lambda表达式，将迭代的实体及其对应的组件数据引用传入lambda表达式。 T为struct，最多支持10个泛型。 流式API方法：支持链式调用来构建复杂查询条件。 |

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| lambda | ForEachEntity<T1, ...> | lambda表达式，最多包含10个组件或标签的实体的委托。 |

**Sample Code**

```
var world = new IECSWorld();
// 创建一个Query，指定查询组件，在查询迭代时会返回组件值，过滤器中设置的组件、标签、共享组件不会在查询迭代时返回值
var query = world.Query<PgdPosition, PgdRotation>().WithAllTag(ITags.Get<TestTag1>());
// 使用ForEachEntity进行查询迭代
query.ForEachEntity((ref PgdPosition position, ref PgdRotation rotation, IEntity entity) => 
{
    // 直接访问和修改组件值
    position.x++;
    rotation.x++;
    // entity是IEntity，可以使用IEntity的各个接口，但结构性变更操作需要使用CommandQueue
});
```

#### ParallelForEach

| Method |
| --- |
| void ParallelForEach(ForEachEntity<T1, ...> lambda) 迭代查询结果的实体并处理lambda表达式，将迭代的实体及其对应的组件数据引用传入lambda表达式。 该接口会根据查询的结果中的ArchetypeChunk数量进行多线程处理。线程分配方式为每一个ArchetypeChunk分配一个线程进行处理，在只有一个ArchetypeChunk的情况下直接在主线中处理。 该接口中线程数量限制最大为运行机器的逻辑核心数/2*1.5，在ArchetypeChunk数量超过最大线程限制时，会按照最大线程数分批次处理。 使用该接口一般查询结果在多ArchetypeChunk且每个ArchetypeChunk数据量相差不大的情况效果最好，若是数据量较少情况下使用该接口可能存在负优化。 |

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| lambda | ForEachEntity<T1, ...> | lambda表达式，最多包含10个组件的实体的委托。 |

**Sample Code**

```
var world = new IECSWorld();
// 创建一个Query，指定查询组件，在查询迭代时会返回组件值，过滤器中设置的组件、标签、共享组件不会在查询迭代时返回值
var query = world.Query<PgdPosition, PgdRotation>().WithAllTag(ITags.Get<TestTag1>());
// 使用ParallelForEach进行并行查询迭代，并行任务按照Archetype划分
query.ParallelForEach((ref PgdPosition position, ref PgdRotation rotation, IEntity entity) => 
{
    // 直接访问和修改组件值
    position.x++;
    rotation.x++;
    // entity是IEntity，可以使用IEntity的各个接口，但结构性变更操作需要使用CommandQueue.TSCommandQueue
});
```

#### ParallelForEach

| Method |
| --- |
| void ParallelForEach(ForEachEntity<T1, ...> lambda，int taskCount) 迭代查询结果的实体并处理lambda表达式，将迭代的实体及其对应的组件数据引用传入lambda表达式。 该接口会通过taskCount入参确定线程数量，将查询结果中每个ArchetypeChunk中的数据按照taskCount平均分配为对应数量的task，每一个task都由一个线程单独处理。当ArchetypeChunk中数据小于10000时，不会按照taskCount分配task，会直接在主线程上处理。 该接口中线程数量限制最大为运行机器的逻辑核心数/2*1.5，在taskCount数量超过最大线程限制时，仅分配最大线程数量进行处理。 使用该接口一般查询结果在少数ArchetypeChunk且ArchetypeChunk中数据量巨大的情况，若是多个ArchetypeChunk中且数据量较少情况下使用该接口可能存在负优化。 |

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| taskCount | int | 手动规划任务数量。 |
| lambda | ForEachEntity<T1, ...> | lambda表达式，最多包含10个组件的实体的委托。 |

**Sample Code**

```
var world = new IECSWorld();
// 创建一个Query，指定查询组件，在查询迭代时会返回组件值，过滤器中设置的组件、标签、共享组件不会在查询迭代时返回值
var query = world.Query<PgdPosition, PgdRotation>().WithAllTag(ITags.Get<TestTag1>());
// 使用ParallelForEach进行并行查询迭代，可以指定并行任务数
query.ParallelForEach((ref PgdPosition position, ref PgdRotation rotation, IEntity entity) => 
{
    // 直接访问和修改组件值
    position.x++;
    rotation.x++;
    // entity是IEntity，可以使用IEntity的各个接口，但结构性变更操作需要使用CommandQueue.TSCommandQueue
}, 3);
```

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
var query = world.Query<PgdPosition, PgdRotation>().WithAllTag(ITags.Get<TestTag1>());
// 打印查询的组件和标签信息。预设组件/标签命名域为"Pgd."，自定义组件/标签/共享组件根据实际情况而定
query.ToString(); // "Query: { Components:[Pgd.PgdPosition, Pgd.PgdRotation], Tags:[TestTag1], SharedComponents:[]}"
```

#### WithAllTags

| Method |
| --- |
| IQuery<T1, ...> WithAllTags(in ITags iTags) 设置查询的标签条件，查询包含所有指定标签的实体。 流式API方法：支持链式调用来构建复杂查询条件。 |

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| iTags | ITags | 标签类型集合。 |

**Return**

| Type | Description |
| --- | --- |
| IQuery<T1, ...> | 返回设置条件的查询实例。 T为struct。 |

**Sample Code**

```
var world = new IECSWorld();
// 创建一个Query，并设置标签过滤条件
var query = world.Query<PgdPosition, PgdRotation>().WithAllTags(ITags.Get<Inactive>());
```

#### WithAnyTags

| Method |
| --- |
| IQuery<T1, ...> WithAnyTags(in ITags iTags) 设置查询的标签条件，查询包含任意指定标签的实体。 流式API方法：支持链式调用来构建复杂查询条件。 |

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| iTags | ITags | 标签类型集合。 |

**Return**

| Type | Description |
| --- | --- |
| IQuery<T1, ...> | 返回设置条件的查询实例。 T为struct。 |

**Sample Code**

```
var world = new IECSWorld();
// 创建一个Query，并设置标签过滤条件
var query = world.Query<PgdPosition, PgdRotation>().WithAnyTags(ITags.Get<Inactive>());
```

#### WithInactive

| Method |
| --- |
| IQuery<T1, ...> WithInactive() 设置查询的标签条件，允许查询未激活的实体。 流式API方法：支持链式调用来构建复杂查询条件。 |

**Return**

| Type | Description |
| --- | --- |
| IQuery<T1, ...> | 返回设置条件的查询实例。 T为struct。 |

**Sample Code**

```
var world = new IECSWorld();
// 创建一个Query，并设置Query会查询Inactive实体条件
var query = world.Query<PgdPosition, PgdRotation>().WithInactive();
```

#### WithoutAllTags

| Method |
| --- |
| IQuery<T1, ...> WithoutAllTags(in ITags iTags) 设置查询的标签条件，查询不包含所有指定标签类型的实体。 流式API方法：支持链式调用来构建复杂查询条件。 |

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| iTags | ITags | 标签类型集合。 |

**Return**

| Type | Description |
| --- | --- |
| IQuery<T1, ...> | 返回设置条件的查询实例。 T为struct。 |

**Sample Code**

```
var world = new IECSWorld();
// 创建一个Query，并设置标签过滤条件
var query = world.Query<PgdPosition, PgdRotation>().WithoutAllTags(ITags.Get<Inactive>());
```

#### WithoutAnyTags

| Method |
| --- |
| IQuery<T1, ...> WithoutAnyTags(in ITags iTags) 设置查询的标签条件，查询不包含任意指定标签类型的实体。 流式API方法：支持链式调用来构建复杂查询条件。 |

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| iTags | ITags | 标签类型集合。 |

**Return**

| Type | Description |
| --- | --- |
| IQuery<T1, ...> | 返回设置条件的查询实例。 T为struct。 |

**Sample Code**

```
var world = new IECSWorld();
// 创建一个Query，并设置标签过滤条件
var query = world.Query<PgdPosition, PgdRotation>().WithoutAnyTags(ITags.Get<Inactive>());
```

#### WithAllComponents

| Method |
| --- |
| IQuery<T1, ...> WithAllComponents(in IComponents components) 设置查询的组件条件，查询包含所有指定组件类型的实体。 流式API方法：支持链式调用来构建复杂查询条件。 |

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| components | IComponents | 组件类型集合。 |

**Return**

| Type | Description |
| --- | --- |
| IQuery<T1, ...> | 返回设置条件的查询实例。 T为struct。 |

**Sample Code**

```
var world = new IECSWorld();
// 创建一个Query，并设置组件过滤条件
var query = world.Query<PgdPosition, PgdRotation>().WithAllComponents(IComponents.Get<PgdScale>());
```

#### WithAnyComponents

| Method |
| --- |
| IQuery<T1, ...> WithAnyComponents(in IComponents components) 设置查询的组件条件，查询包含任意指定组件类型的实体。 流式API方法：支持链式调用来构建复杂查询条件。 |

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| components | IComponents | 组件类型集合。 |

**Return**

| Type | Description |
| --- | --- |
| IQuery<T1, ...> | 返回设置条件的查询实例。 T为struct。 |

**Sample Code**

```
var world = new IECSWorld();
// 创建一个Query，并设置组件过滤条件
var query = world.Query<PgdPosition, PgdRotation>().WithAnyComponents(IComponents.Get<PgdScale>());
```

#### WithoutAllComponents

| Method |
| --- |
| IQuery<T1, ...> WithoutAllComponents(in IComponents components) 设置查询的组件条件，查询不包含所有指定组件类型的实体。 流式API方法：支持链式调用来构建复杂查询条件。 |

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| components | IComponents | 组件类型集合。 |

**Return**

| Type | Description |
| --- | --- |
| IQuery<T1, ...> | 返回设置条件的查询实例。 T为struct。 |

**Sample Code**

```
var world = new IECSWorld();
// 创建一个Query，并设置组件过滤条件
var query = world.Query<PgdPosition, PgdRotation>().WithoutAllComponents(IComponents.Get<PgdScale>());
```

#### WithoutAnyComponents

| Method |
| --- |
| IQuery<T1, ...> WithoutAnyComponents(in IComponents components) 设置查询的组件条件，查询不包含任意指定组件类型的实体。 流式API方法：支持链式调用来构建复杂查询条件。 |

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| components | IComponents | 组件类型集合。 |

**Return**

| Type | Description |
| --- | --- |
| IQuery<T1, ...> | 返回设置条件的查询实例。 T为struct。 |

**Sample Code**

```
var world = new IECSWorld();
// 创建一个Query，并设置组件过滤条件
var query = world.Query<PgdPosition, PgdRotation>().WithoutAnyComponents(IComponents.Get<PgdScale>());
```

#### HasValue<TComponent, TValue>

| Method |
| --- |
| IQuery<T1, ...> HasValue<TComponent, TValue>(TValue value) 设置查询的索引组件条件，查询具有指定组件值的索引组件的实体。 TComponent为ILookup<TValue>。 流式API方法：支持链式调用来构建复杂查询条件。 |

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| value | TValue | 索引组件值。 |

**Return**

| Type | Description |
| --- | --- |
| IQuery<T1, ...> | 返回设置条件的查询实例。 T为struct。 |

**Sample Code**

```
var world = new IECSWorld();
// 创建一个Query，并设置Lookup过滤条件
var query = world.Query<PgdPosition, PgdRotation>().HasValue<LookupName, string>("test");
```

#### ValueInRange<TComponent, TValue>

| Method |
| --- |
| IQuery<T1, ...> ValueInRange<TComponent, TValue>(TValue min, TValue max) 设置查询的索引组件条件，查询具有指定索引组件且组件值在指定范围内的实体。 TComponent为ILookup<TValue>，TValue为IComparable<TValue>。 流式API方法：支持链式调用来构建复杂查询条件。 |

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| min | TValue | 范围查找的下界。 |
| max | TValue | 范围查找的上界。 |

**Return**

| Type | Description |
| --- | --- |
| IQuery<T1, ...> | 返回设置条件的查询实例。 T为struct。 |

**Sample Code**

```
var world = new IECSWorld();
// 创建一个Query，并设置Lookup过滤条件
var query = world.Query<PgdPosition, PgdRotation>().ValueInRange<LookupInt, int>(3, 8);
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
var query = world.Query<PgdPosition, PgdRotation>();
// 将Query匹配的所有实体转换成EntitySet
var entitySet = query.ToEntitySet();
```

#### FreezeFilter

| Method |
| --- |
| IQuery<T1, ...> FreezeFilter() 冻结查询的过滤器，冻结后禁止修改查询过滤条件。 流式API方法：支持链式调用来构建复杂查询条件。 |

**Return**

| Type | Description |
| --- | --- |
| IQuery<T1, ...> | 冻结过滤器的查询实例。 T为struct。 |

**Sample Code**

```
var world = new IECSWorld();
// 创建一个Query，冻结过滤器，冻结后不能再修改过滤条件
var query = world.Query<PgdPosition, PgdRotation>().FreezeFilter();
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
| sharedComponents | IComponents | 共享组件类型集合，默认为default。 |

**Return**

| Type | Description |
| --- | --- |
| bool | true：表示查询实例与输入的组件类型和标签类型相匹配。false：表示查询实例与输入的组件类型和标签类型不匹配。 |

**Sample Code**

```
var world = new IECSWorld();
// 创建一个Query，并设置过滤条件
var query = world.Query<PgdPosition, PgdRotation>().WithAllTags(ITags.Get<TestTag1>()).WithoutAllTags(ITags.Get<TestTag2>());
// 判断输入条件是否满足Query的所有过滤条件
query.IsMatch(IComponents.Get<PgdPosition, PgdRotation>(), ITags.Get<TestTag1>()); // true
query.IsMatch(IComponents.Get<PgdPosition, PgdRotation>(), ITags.Get<TestTag2>()); // false
```

#### WithAllSharedComponents

| Method |
| --- |
| IQuery<T1, ...> WithAllSharedComponents(in IComponents sharedComponents) 设置查询的共享组件条件，查询包含所有指定共享组件类型的实体。 |

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| sharedComponents | IComponents | 共享组件类型集合。 |

**Return**

| Type | Description |
| --- | --- |
| IQuery<T1, ...> | 返回设置共享组件条件的查询实例。 T为struct。 |

**Sample Code**

```
var world = new IECSWorld();
// 创建一个Query，并设置共享组件过滤条件
var query = world.Query<PgdPosition, PgdRotation>().WithAllSharedComponents(IComponents.GetSharedSet<SharedComponent1>());
```

#### WithAnySharedComponents

| Method |
| --- |
| IQuery<T1, ...> WithAnySharedComponents(in IComponents sharedComponents) 设置查询的共享组件条件，查询包含任意指定共享组件类型的实体。 |

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| sharedComponents | IComponents | 共享组件类型集合。 |

**Return**

| Type | Description |
| --- | --- |
| IQuery<T1, ...> | 返回设置共享组件条件的查询实例。 T为struct。 |

**Sample Code**

```
var world = new IECSWorld();
// 创建一个Query，并设置共享组件过滤条件
var query = world.Query<PgdPosition, PgdRotation>().WithAnySharedComponents(IComponents.GetSharedSet<SharedComponent1>());
```

#### WithoutAllSharedComponents

| Method |
| --- |
| IQuery<T1, ...> WithoutAllSharedComponents(in IComponents sharedComponents) 设置查询的共享组件条件，查询不包含所有指定共享组件类型的实体。 |

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| sharedComponents | IComponents | 共享组件类型集合。 |

**Return**

| Type | Description |
| --- | --- |
| IQuery<T1, ...> | 返回设置共享组件条件的查询实例。 T为struct。 |

**Sample Code**

```
var world = new IECSWorld();
// 创建一个Query，并设置共享组件过滤条件
var query = world.Query<PgdPosition, PgdRotation>().WithoutAllSharedComponents(IComponents.GetSharedSet<SharedComponent1>());
```

#### WithoutAnySharedComponents

| Method |
| --- |
| IQuery<T1, ...> WithoutAnySharedComponents(in IComponents sharedComponents) 设置查询的共享组件条件，查询不包含任意指定共享组件类型的实体。 |

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| sharedComponents | IComponents | 组件类型集合。 |

**Return**

| Type | Description |
| --- | --- |
| IQuery<T1, ...> | 返回设置共享组件条件的查询实例。 T为struct。 |

**Sample Code**

```
var world = new IECSWorld();
// 创建一个Query，并设置共享组件过滤条件
var query = world.Query<PgdPosition, PgdRotation>().WithoutAnySharedComponents(IComponents.GetSharedSet<SharedComponent1>());
```

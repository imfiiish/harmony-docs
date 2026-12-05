---
title: "IECSWorld"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/world-iecsworld-0000002477111169
fileName: world-iecsworld-0000002477111169
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 花瓣游戏数据驱动（PGD） > C# > World"
updated: "2026-10-26 08:59:37"
---
# IECSWorld

| Class/Struct Info |
| --- |
| public sealed class IECSWorld : EcsWorldBase ECSWorld类，继承EcsWorldBase，提供完整的ECSWorld能力。 |

#### Constructor Summary

| Constructor Name And Description |
| --- |
| [IECSWorld](#section6236112513117)() 创建World。 |

#### Property Summary

| Name | Type | Description |
| --- | --- | --- |
| EntityNum | int | World中的实体数量。 |
| ArchetypesCount | int | World维护的原型数量。 |
| ShrinkRatio | double | 启用缩容操作的容量实体比例。 |
| TotalArchsCapacity | long | 总原型容量。 |
| SpecialEntities | QueryEntities | 特殊实体集合。 |
| Archetypes | ReadOnlySpan<archetype> | World中的原型集合。 |
| EventHub | EventHub | 事件处理器。 |
| WorldInfo | EcsWorldInfo | World基本信息结构体。 |
| EntityHead | IEntity | World中主实体树的根实体。 |
| Entities | QueryEntities | World中所有实体的集合。 |
| Capacity | int | World可存储实体的容量。 |
| RecycleIdsActive | bool | 实体标识重用功能标志。 |
| NodeMaxId | int | 最大实体标识。 |
| PgdSystemManager | PgdSystemCollection | World根系统集合。 |
| OnComponentChanged | Action<ComponentChangedEvent> | 组件变更事件处理器。 通过“+=”和“-=”注册和移除事件处理器。 |
| OnEntityCreated | Action<EntityCreatedEvent> | 实体创建事件处理器。 通过“+=”和“-=”注册和移除事件处理器。 |
| OnEntityDestroyed | Action<EntityDestroyedEvent> | 实体删除事件处理器。 通过“+=”和“-=”注册和移除事件处理器。 |
| OnTagChanged | Action<TagChangedEvent> | 标签变更事件处理器。 通过“+=”和“-=”注册和移除事件处理器。 |
| OnChildEntityChanged | Action<ChildEntityChangedEvent> | 子实体变更事件处理器。 通过“+=”和“-=”注册和移除事件处理器。 |
| OnSystemChanged | Action<SystemChangedEvent> | static属性。 系统变更事件处理器。 通过“+=”和“-=”注册和移除事件处理器。 |
| IsEventHubEnabled | bool | 表示EventHub启用状态的属性。 |

Sample Code

```
var world = new IECSWorld();
// 定义、注册、移除组件变更事件处理器
Action<ComponentChangedEvent> componentChanged = (args) =>
{
    /*事件逻辑*/
};
world.OnComponentChanged += componentChanged;
world.OnComponentChanged -= componentChanged;
// 定义、注册、移除标签变更事件处理器
Action<TagChangedEvent> tagChanged = (args) =>
{
    /*事件逻辑*/
};
world.OnTagChanged += tagChanged;
world.OnTagChanged -= tagChanged;
// 定义、注册、移除实体创建事件处理器
Action<EntityCreatedEvent> entityCreated = (args) =>
{
    /*事件逻辑*/
};
world.OnEntityCreated += entityCreated;
world.OnEntityCreated -= entityCreated;
// 定义、注册、移除实体删除事件处理器
Action<EntityDestroyedEvent> entityDestroyed = (args) =>
{
    /*事件逻辑*/
};
world.OnEntityDestroyed += entityDestroyed;
world.OnEntityDestroyed -= entityDestroyed;
// 定义、注册、移除子实体变更事件处理器
Action<ChildEntityChangedEvent> childEntityChanged = (args) =>
{
    /*事件逻辑*/
};
world.OnChildEntityChanged += childEntityChanged;
world.OnChildEntityChanged -= childEntityChanged;
// 定义、注册、移除系统变更事件处理器
Action<SystemChangedEvent> systemAdd = (args) =>
{
    /*事件逻辑*/
};
// 系统事件是静态属性
EcsWorldBase.OnSystemChanged += systemAdd;
EcsWorldBase.OnSystemChanged -= systemAdd;
// 可通过IsEventHubEnabled字段查看EventHub启用状态，默认禁用
world.IsEventHubEnabled; // 此时为false
```

#### Method Summary

| Qualifier and Type | Method Name and Description |
| --- | --- |
| string | [ToString](#section1031617010220)() 返回World实体数量信息字符串。 |
| Archetype | [GetCreateArchetype](#section192393612328)(in IComponents components, in ITags tags = default) 获取存储指定组件和标签的原型，若没有则会创建对应原型。 |
| Archetype | [GetCreateArchetype](#section008115322)(in ITags tags) 获取存储指定标签的原型，若没有则会创建对应原型。 |
| Archetype | [GetArchetype](#section1533571116329)(in IComponents components, in ITags iTags) 查找存储指定组件和标签的原型。 |
| IQuery | [Query](#section17696161115324)() 创建查询体。 |
| IQuery<T1, ...> | [Query](#section19313121322)<T1, ...>() 创建查询体。 |
| IQuery | [Query](#section19313121322)(QueryFilter filter) 创建查询体，并给查询体设置过滤器， |
| IQuery<T1, ...> | [Query<T1, ...>](#section27891965588)(QueryFilter filter) 创建查询体，并给查询体设置过滤器， |
| IQuery<T1, ...> | [Query<T1, ...>](#section9337161220325)(QueryPattern<T1, ...> queryPattern) 创建查询体，并给查询体设置过滤器， |
| IQuery<TR> | [QueryRelation<TR>](#section075811263220)() 创建关系查询体。 |
| IQuery<TR> | [QueryRelation<TR>](#section17822013113212)(QueryFilter filter) 创建关系查询体，并给查询体设置查询过滤器。 |
| BatchEntityBuilder | [GetBatchBuilder](#section8444201316325)(bool autoRelease = true) 获取批量构造器，默认自动释放。 |
| IEntity | [GetSpecialEntity](#section12770101316320)(string specialId) 获取指定标识的特殊实体。 |
| void | [RegisterSystem](#section151471914183215)(PgdSystemBase system) 注册系统，开发者定义的系统均须通过此接口注册。 |
| void | [RegisterSystem](#section85131714173220)(PgdSystemBase system, int index) 注册系统，可指定注册系统的位置。 |
| void | [RemoveSystem](#section386941443215)(PgdSystemBase system) 移除系统。 |
| PgdSystemCollection | [FindCollection](#section1181161533218)(string systemName, bool recursive) 查找指定名称对应的系统集合，可以选择是否递归查找。 |
| T | [FindSystem<T>](#section1253311543213)(bool recursive) 查找指定类型的系统，可以选择是否递归查找。 |
| void | [Update](#section1991812151327)(UpdateTick tick = default) World更新入口函数。 |
| ref EntityHandler | [GetEntityNode](#section1226714167320)(int id) 获取指定实体的节点处理器。 |
| IEntity | [GetEntityById](#section17321917123217)(int id) 获取指定标识的实体。 |
| bool | [TryGetEntityById](#section1820619186327)(int id, out IEntity entity) 尝试获取指定标识的实体。 |
| IEntity | [CreateEntity](#section17601121893211)() 创建默认实体。 |
| IEntity | [CreateEntity](#section392221812321)(int id) 创建指定标识的实体。 |
| IEntity | [CreateEntity](#section1526651918327)(this IECSWorld world, in ITags iTags) 创建实体，并添加指定标签。 |
| IEntity | [CreateEntity<T1, ...>](#section16596619103216)(this IECSWorld world, T1 component1, in ITags iTags = default) 创建实体，并添加指定组件和标签。 |
| void | [SetWorldHead](#section6969719113212)(IEntity entity) 设置World主实体树的根实体。 |
| int | [EnsureEntityCapacity](#section1125916207329)(int additionalCapacity) 确认World实体内存容量是否满足所需额外容量，若不足则执行扩容。 |
| CommandQueue | [GetCommandQueue](#section6629520183213)() 获取指令队列，用于记录循环迭代过程中的结构性变更操作。 |
| IQuery<TS1, ...> | [QueryShared<TS1, ...>](#section1361415338256)() 创建共享组件查询体。 |
| IQuery<TS1, ...> | [QueryShared<TS1, ...>](#section429215313264)(QueryFilter filter) 创建共享组件查询体，且并给查询体设置过滤器。 |
| void | [RegisterHandler<TEvent>](#section152395518264)(Action<TEvent> handler) 注册事件处理器。 |
| void | [UnregisterHandler<TEvent>](#section2084212772614)(Action<TEvent> handler) 注销事件处理器。 |
| void | [Publish<TEvent>](#section67211918262)(in TEvent evt) 发布事件到所有注册的处理器。 |
| void | [PublishBatch<TEvent>](#section16136111017263)(ReadOnlySpan<TEvent> events) 批量发布事件。 |
| int | [GetHandlerCount<TEvent>](#section817615110265)() 获取指定事件类型的处理器数量。 |
| bool | [HasHandlers<TEvent>](#section1018781210266)() 检查是否有注册的事件处理器。 |
| int | [GetHandlersCount](#section121831113102617)() 获取注册的事件处理器总数。 |
| int | [GetEventCount](#section219341442614)() 获取注册了事件处理器的事件类型数量。 |
| void | [EnableEventHub](#section6222815182615)() 启用EventHub。 |
| void | [DisableEventHub](#section9307516122614)() 关闭EventHub。 |

#### Constructors

#### IECSWorld

| Constructor Name And Description |
| --- |
| IECSWorld() 创建World。 |

**Sample Code**

```
// 创建world
var world = new IECSWorld();
```

#### Methods

#### ToString

| Method |
| --- |
| string ToString() 返回World实体数量信息字符串。 |

**Return**

| Type | Description |
| --- | --- |
| string | World实体数量。 |

**Sample Code**

```
var world = new IECSWorld();
world.CreateEntity();
// 打印世界信息
world.ToString(); // "Entities: {1}, Archetypes: {1}, CachedBatchedProcessor: {0}, CachedBatchedBuilder: {0}"
```

#### GetCreateArchetype

| Method |
| --- |
| Archetype GetCreateArchetype(in IComponents components, in ITags tags = default, in IComponents sharedComponentSet = default) 获取存储指定组件和标签的原型，若没有则会创建对应原型。 |

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| components | IComponents | 组件类型集合。 |
| tags | ITags | 标签类型集合。 未输入时默认为default。 |
| sharedComponentSet | IComponents | 共享组件类型集合。 未输入时默认为default。 |

**Return**

| Type | Description |
| --- | --- |
| Archetype | 原型。 |

**Sample Code**

```
var world = new IECSWorld();
// 获取或创建Archetype。若存在与输入匹配的Archetype，则返回该Archetype；若没有，则创建一个对应的Archetype并返回
// 标签集合和共享组件集合可以不输入，不输入时默认为空
var posArchetype = world.GetCreateArchetype(IComponents.Get<PgdPosition>());
```

#### GetCreateArchetype

| Method |
| --- |
| Archetype GetCreateArchetype(in ITags tags) 获取存储指定标签的原型，若没有则会创建对应原型。 |

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| tags | ITags | 标签类型集合。 |

**Return**

| Type | Description |
| --- | --- |
| Archetype | 原型。 |

**Sample Code**

```
var world = new IECSWorld();
// 获取或创建Archetype。若存在与输入匹配的Archetype，则返回该Archetype；若没有，则创建一个对应的Archetype并返回
// 支持只输入标签集合的接口
var archetype = world.GetCreateArchetype(ITags.Get<Inactive>());
```

#### GetArchetype

| Method |
| --- |
| Archetype GetArchetype(in IComponents components, in ITags iTags, in IComponents sharedComponentSet = default) 查找存储指定组件和标签的原型。 |

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| components | IComponents | 组件类型集合。 |
| tags | ITags | 标签类型集合。 |
| sharedComponentSet | IComponents | 共享组件类型集合。 未输入时默认为default。 |

**Return**

| Type | Description |
| --- | --- |
| Archetype | 原型。 |

**Sample Code**

```
var world = new IECSWorld();
// 获取Archetype。若不存在匹配的Archetype，则返回null
// 共享组件集合可以不输入，不输入时默认为空
var archetype = world.GetArchetype(IComponents.Get<PgdPosition>(), ITags.Get<Inactive>());
```

#### Query

| Method |
| --- |
| IQuery Query() 创建查询体。 T为IComponent，支持最多指定10种组件。 |

**Return**

| Type | Description |
| --- | --- |
| IQuery | 查询体。 |

**Sample Code**

```
var world = new IECSWorld();
// 创建查询体
var query = world.Query<PgdPosition>();
```

#### Query

| Method |
| --- |
| IQuery<T1, ...> Query<T1, ...>() 创建查询体。 T为IComponent，支持最多指定10种组件。 |

**Return**

| Type | Description |
| --- | --- |
| IQuery | 查询体。 |

**Sample Code**

```
var world = new IECSWorld();
// 创建查询体
var query = world.Query<PgdPosition>();
```

#### Query

| Method |
| --- |
| IQuery Query(QueryFilter filter) 创建查询体，并给查询体设置过滤器。 T为IComponent，支持最多指定10种组件。 |

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| filter | QueryFilter | 查询过滤器。 |

**Return**

| Type | Description |
| --- | --- |
| IQuery | 查询体。 |

**Sample Code**

```
var world = new IECSWorld();
var filter = new QueryFilter().WithInactive();
// 创建查询体，并输入查询过滤器
var query = world.Query<PgdPosition>(filter);
```

#### Query<T1, ...>

| Method |
| --- |
| IQuery<T1, ...> Query<T1, ...>(QueryFilter filter) 创建查询体，并给查询体设置过滤器。 T为IComponent，支持最多指定10种组件。 |

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| filter | QueryFilter | 查询过滤器。 |

**Return**

| Type | Description |
| --- | --- |
| IQuery | 查询体。 |

**Sample Code**

```
var world = new IECSWorld();
var filter = new QueryFilter().WithInactive();
// 创建查询体，并输入查询过滤器
var query = world.Query<PgdPosition>(filter);
```

#### Query<T1, ...>

| Method |
| --- |
| IQuery<T1, ...> Query<T1, ...>(QueryPattern<T1, ...> queryPattern) 创建查询体，并给查询体设置指定组件。 T为IComponent，支持最多指定10种组件。 |

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| queryPattern | QueryPattern<T1, ...> | 组件类型签名。 |

**Return**

| Type | Description |
| --- | --- |
| IQuery | 查询体。 |

**Sample Code**

```
var world = new IECSWorld();
// 通过QueryPattern创建查询体
var query = world.Query(QueryPattern.Get<PgdPosition>()); // 等于world.Query<PgdPosition>()
```

#### QueryRelation<TR>

| Method |
| --- |
| IQuery<TR> QueryRelation<TR>() 创建关系查询体。 TR为IRelation。 |

**Return**

| Type | Description |
| --- | --- |
| IQuery<TR> | 查询体。 |

**Sample Code**

```
var world = new IECSWorld();
// 创建关系组件查询体
var query = world.QueryRelation<TestRelation>();
```

#### QueryRelation<TR>

| Method |
| --- |
| IQuery<TR> QueryRelation<TR>(QueryFilter filter) 创建关系查询体，并给查询体设置查询过滤器。 TR为IRelation。 |

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| filter | QueryFilter | 查询过滤器。 |

**Return**

| Type | Description |
| --- | --- |
| IQuery<TR> | 查询体。 |

**Sample Code**

```
var world = new IECSWorld();
var filter = new QueryFilter().WithInactive();
// 创建关系组件查询体，并设置查询过滤器
var query = world.QueryRelation<TestRelation>(filter);
```

#### GetBatchBuilder

| Method |
| --- |
| BatchEntityBuilder GetBatchBuilder(bool autoRelease = true) 获取批量构造器，默认自动释放。 |

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| autoRelease | bool | 批量构造器自动释放标志。 |

**Return**

| Type | Description |
| --- | --- |
| BatchEntityBuilder | 批量构造器。 |

**Sample Code**

```
var world = new IECSWorld();
// 获取批量构造器
var batch = world.GetBatchBuilder();
```

#### GetSpecialEntity

| Method |
| --- |
| IEntity GetSpecialEntity(string specialId) 获取指定标识的特殊实体。 |

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| specialId | string | 特殊实体组件的特殊标识。 |

**Return**

| Type | Description |
| --- | --- |
| IEntity | 包含指定特殊标识的特殊实体。 |

**Sample Code**

```
var world = new IECSWorld();
var entity = world.CreateEntity(new SpecialEntity{uid = "special"});
// 获取拥有指定特殊标识的实体
world.GetSpecialEntity("special"); // 返回entity
```

#### RegisterSystem

| Method |
| --- |
| void RegisterSystem(PgdSystemBase system) 注册系统，开发者定义的系统均须通过此接口注册。 |

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| system | PgdSystemBase | 系统。 |

**Sample Code**

```
var world = new IECSWorld();
var system = new MoveSystem();
// 注册系统/系统集合
world.RegisterSystem(system);
```

#### RegisterSystem

| Method |
| --- |
| void RegisterSystem(PgdSystemBase system, int index) 注册系统，可指定注册系统的位置。 |

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| system | PgdSystemBase | 系统。 |
| index | int | 注册位置。 |

**Sample Code**

```
var world = new IECSWorld();
var system = new MoveSystem();
// 注册系统/系统集合，并指定注册位置，位置影响更新顺序
world.RegisterSystem(system, 2);
```

#### RemoveSystem

| Method |
| --- |
| void RemoveSystem(PgdSystemBase system) 移除系统。 |

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| system | PgdSystemBase | 系统。 |

**Sample Code**

```
var world = new IECSWorld();
var system = new MoveSystem();
world.RegisterSystem(system);
// 移除系统/系统集合
world.RemoveSystem(system);
```

#### FindCollection

| Method |
| --- |
| PgdSystemCollection FindCollection(string systemName, bool recursive) 查找指定名称对应的系统集合，可以选择是否递归查找。 |

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| systemName | string | 名称。 |
| recursive | bool | 递归标识： recursive为true，则会遍历每个系统/系统集合的子系统/系统集合。recursive为false，则只会查找根系统集合的子系统/系统集合。 |

**Return**

| Type | Description |
| --- | --- |
| PgdSystemCollection | 系统集合。 |

**Sample Code**

```
var world = new IECSWorld();
var collection1 = new TestCollection("TestCollection1");
var collection2 = new TestCollection("TestCollection2");
collection1.Add(collection2);
world.RegisterSystem(collection1);
// 在world中查找目标PgdSystemCollection，recursive为false，则不会递归查找子系统集合的子系统集合
world.FindCollection("TestCollection2", false); // null
// recursive为true，则会递归查找子系统集合的子系统集合
collection1.FindCollection("TestCollection2", true); // 返回collection2
```

#### FindSystem<T>

| Method |
| --- |
| T FindSystem<T>(bool recursive) 查找指定类型的系统，可以选择是否递归查找。 T为PgdSystemBase。 |

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| recursive | bool | 递归标识： recursive为true，则会遍历每个系统/系统集合的子系统/系统集合。recursive为false，则只会查找根系统集合的子系统/系统集合。 |

**Return**

| Type | Description |
| --- | --- |
| T | 系统。 |

**Sample Code**

```
var world = new IECSWorld();
var collection1 = new TestCollection("TestCollection1");
var moveSystem = new MoveSystem();
collection1.Add(moveSystem);
world.RegisterSystem(collection1);
// 在world中查找目标PgdSystem，recursive为false，则不会递归查找子系统集合的子系统
world.FindSystem<MoveSystem>(false); // null
// recursive为true，则会递归查找子系统集合的子系统
world.FindSystem<MoveSystem>(true); // 返回moveSystem
```

#### Update

| Method |
| --- |
| void Update(UpdateTick tick = default) World更新入口函数。 |

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| tick | UpdateTick | 当前帧的时间信息。 |

**Sample Code**

```
var world = new IECSWorld();
// 更新系统，会执行world中注册的所有系统/系统集合更新逻辑
// 不输入UpdateTick，则为默认值（默认值均为0）
world.Update()
```

#### GetEntityNode

| Method |
| --- |
| ref readonly EntityHandler GetEntityNode(int id) 获取指定实体的节点处理器。 |

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| id | int | 实体标识。 |

**Return**

| Type | Description |
| --- | --- |
| ref EntityHandler | 实体节点处理器只读引用。 |

**Sample Code**

```
var world = new IECSWorld();
// 获取指定id的实体的EntityHandler
var handler = world.GetEntityNode(1);
```

#### GetEntityById

| Method |
| --- |
| IEntity GetEntityById(int id) 获取指定标识的实体，输入id不合法会抛出异常。 |

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| id | int | 实体标识。 |

**Return**

| Type | Description |
| --- | --- |
| IEntity | 实体。 |

**Sample Code**

```
var world = new IECSWorld();
// 获取指定id的实体
var entity = world.GetEntityById(1);
```

#### TryGetEntityById

| Method |
| --- |
| bool TryGetEntityById(int id, out IEntity entity) 尝试获取指定标识的实体。 |

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| id | int | 实体标识。 |
| entity | IEntity | 输出实体。 |

**Return**

| Type | Description |
| --- | --- |
| bool | true：表示获取成功。false：表示获取失败，例如id不合法，或实体已删除。 |

**Sample Code**

```
var world = new IECSWorld();
// 安全获取指定id的实体
if (world.TryGetEntityById(1, out IEntity entity))
{
    /*处理逻辑*/
}
```

#### CreateEntity

| Method |
| --- |
| IEntity CreateEntity() 创建默认实体。 |

**Return**

| Type | Description |
| --- | --- |
| IEntity | 实体。 |

**Sample Code**

```
var world = new IECSWorld();
// 创建实体，自动分配id
var entity = world.CreateEntity();
```

#### CreateEntity

| Method |
| --- |
| IEntity CreateEntity(int id) 创建指定标识的实体。 |

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| id | int | 实体标识。 |

**Return**

| Type | Description |
| --- | --- |
| IEntity | 实体。 |

**Sample Code**

```
var world = new IECSWorld();
// 创建实体，并指定id
var entity = world.CreateEntity(1);
```

#### CreateEntity

| Method |
| --- |
| IEntity CreateEntity(this IECSWorld world, in ITags iTags) 创建实体，并添加指定标签。 |

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| world | IECSWorld | 作用World。 |
| iTags | ITags | 添加的标签。 |

**Return**

| Type | Description |
| --- | --- |
| IEntity | 实体。 |

**Sample Code**

```
var world = new IECSWorld();
// 创建实体，并添加指定标签
var entity = world.CreateEntity(ITags.Get<TestTag1, TestTag2>());
```

#### CreateEntity<T1, ...>

| Method |
| --- |
| IEntity CreateEntity<T1, ...>(this IECSWorld world, T1 component1, in ITags iTags = default) 创建实体，并添加指定组件和标签。 T为IComponent，最多支持添加10种组件。 |

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| world | IECSWorld | 作用World。 |
| component1~10 | T1~10 | 组件类型。 |
| iTags | ITags | 添加的标签。 |

**Return**

| Type | Description |
| --- | --- |
| IEntity | 实体。 |

**Sample Code**

```
var world = new IECSWorld();
// 创建实体，并添加指定组件和标签（可以不输入标签）
var entity = world.CreateEntity(new PgdPosition(), ITags.Get<TestTag1, TestTag2>());
```

#### SetWorldHead

| Method |
| --- |
| void SetWorldHead(IEntity entity) 设置world主实体树的根实体。 |

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| entity | IEntity | 源实体。 |

**Sample Code**

```
var world = new IECSWorld();
var entity = world.CreateEntity();
// 设置根实体
world.SetWorldHead(entity);
```

#### EnsureEntityCapacity

| Method |
| --- |
| int EnsureEntityCapacity(int additionalCapacity) 确认World实体内存容量是否满足所需额外容量，若不足则执行扩容。 |

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| additionalCapacity | int | 新增容量需求。 |

**Return**

| Type | Description |
| --- | --- |
| int | 当前可用容量。 |

**Sample Code**

```
var world = new IECSWorld();
// 确认实体容量，初始容量为128，0保留，可用127
127, world.EnsureEntityCapacity(0); // 127
// 输入的所需容量大于当前可用容量，则会扩容
world.EnsureEntityCapacity(200); // 200
```

#### GetCommandQueue

| Method |
| --- |
| CommandQueue GetCommandQueue() 获取指令队列，用于记录循环迭代过程中的结构性变更操作。 |

**Return**

| Type | Description |
| --- | --- |
| CommandQueue | 指令队列。 |

**Sample Code**

```
var world = new IECSWorld();
// 获取CommandQueue
var commandQueue = world.GetCommandQueue();
```

#### QueryShared<TS1, ...>

| Method |
| --- |
| IQuery<TS1, ...> QueryShared<TS1, ...>() 创建共享组件查询体。 TS为IShared，支持最多指定10种共享组件。 |

**Return**

| Type | Description |
| --- | --- |
| IQuery<TS1, ...> | 查询体。 |

**Sample Code**

```
var world = new IECSWorld();
// 创建共享组件查询体
var query = world.QueryShared<SharedComponent1>();
```

#### QueryShared<TS1, ...>

| Method |
| --- |
| IQuery<TS1, ...> QueryShared<TS1, ...>(QueryFilter filter) 创建共享组件查询体，且并给查询体设置过滤器。 TS为IShared，支持最多指定10种共享组件。 |

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| filter | QueryFilter | 查询过滤器。 |

**Return**

| Type | Description |
| --- | --- |
| IQuery<TS1, ...> | 查询体。 |

**Sample Code**

```
var world = new IECSWorld();
var filter = new QueryFilter().WithInactive();
// 创建共享组件查询体，并设置查询过滤器
var query = world.QueryShared<SharedComponent1>(filter);
```

#### RegisterHandler<TEvent>

| Method |
| --- |
| void RegisterHandler<TEvent>(Action<TEvent> handler) 注册事件处理器。 TEvent为IEvent。 |

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| handler | Action<TEvent> | 事件处理器委托。 |

**Sample Code**

```
var world = new IECSWorld();
// 定义并注册自定义事件处理器
Action<MyEvent> myHandler = (evt) =>
{
    /*处理逻辑*/
};
world.RegisterHandler(myHandler);
```

#### UnregisterHandler<TEvent>

| Method |
| --- |
| void UnregisterHandler<TEvent>(Action<TEvent> handler) 注销事件处理器。 TEvent为IEvent。 |

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| handler | Action<TEvent> | 要注销的事件处理器委托。 |

**Sample Code**

```
var world = new IECSWorld();
// 定义并注册自定义事件处理器
Action<MyEvent> myHandler = (evt) =>
{
    /*处理逻辑*/
};
world.RegisterHandler(myHandler);
// 移除自定义事件处理器
world.UnregisterHandler(myHandler);
```

#### Publish<TEvent>

| Method |
| --- |
| void Publish<TEvent>(in TEvent evt) 发布事件到所有注册的处理器。 |

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| evt | TEvent | 要发布的事件实例。 |

**Sample Code**

```
var world = new IECSWorld();
// 定义并注册自定义事件处理器
Action<MyEvent> myHandler = (evt) =>
{
    /*处理逻辑*/
};
world.RegisterHandler(myHandler);
// 发布事件，执行该事件注册的所有事件处理器
var event1 = new MyEvent();
world.Publish(event1);
```

#### PublishBatch<TEvent>

| Method |
| --- |
| void PublishBatch<TEvent>(ReadOnlySpan<TEvent> events) 批量发布事件。 TEvent为IEvent。 |

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| events | ReadOnlySpan<TEvent> | 要发布的事件集合。 |

**Sample Code**

```
var world = new IECSWorld();
// 定义并注册自定义事件处理器
Action<MyEvent> myHandler = (evt) =>
{
    /*处理逻辑*/
};
world.RegisterHandler(myHandler);
// 批量发布事件
var event1 = new MyEvent();
var event2 = new MyEvent();
var batch = new[] { event1, event2 };
world.PublishBatch<MyEvent>(batch);
```

#### GetHandlerCount<TEvent>

| Method |
| --- |
| int GetHandlerCount<TEvent>() 获取指定事件类型的处理器数量。 TEvent为IEvent。 |

**Return**

| Type | Description |
| --- | --- |
| int | 处理器数量。 |

**Sample Code**

```
var world = new IECSWorld();
// 定义并注册自定义事件处理器
Action<MyEvent> myHandler = (evt) =>
{
    /*处理逻辑*/
};
world.RegisterHandler(myHandler);
// 获取指定事件注册的处理器数量
world.GetHandlerCount<MyEvent>(); // 1
```

#### HasHandlers<TEvent>

| Method |
| --- |
| bool HasHandlers<TEvent>() 检查是否有注册的事件处理器。 TEvent为IEvent。 |

**Return**

| Type | Description |
| --- | --- |
| bool | true：有处理器。false：没有处理器。 |

**Sample Code**

```
var world = new IECSWorld();
// 定义并注册自定义事件处理器
Action<MyEvent> myHandler = (evt) =>
{
    /*处理逻辑*/
};
world.RegisterHandler(myHandler);
// 判断指定时间是否注册了处理器
world.HasHandlers<MyEvent>(); // true
```

#### GetHandlersCount

| Method |
| --- |
| int GetHandlersCount() 获取注册的事件处理器总数。 |

**Return**

| Type | Description |
| --- | --- |
| int | 注册的事件处理器总数。 |

**Sample Code**

```
var world = new IECSWorld();
// 定义并注册自定义事件处理器
Action<MyEvent> myHandler = (evt) =>
{
    /*处理逻辑*/
};
world.RegisterHandler(myHandler);
// 获取所有事件处理器总数，Component和Tag各有一个内置事件
world.GetHandlersCount(); // 3
```

#### GetEventCount

| Method |
| --- |
| int GetEventCount() 获取注册了事件处理器的事件类型数量。 |

**Return**

| Type | Description |
| --- | --- |
| int | 注册了事件处理器的事件类型数量。 |

**Sample Code**

```
var world = new IECSWorld();
// 定义并注册自定义事件处理器
Action<MyEvent> myHandler = (evt) =>
{
    /*处理逻辑*/
};
world.RegisterHandler(myHandler);
// 获取注册了处理器的事件种类数量，Component和Tag各有一个内置事件
world.GetEventCount(); // 3
```

#### EnableEventHub

| Method |
| --- |
| void EnableEventHub() 启用EventHub。 |

**Sample Code**

```
var world = new IECSWorld();
// 启用事件模块
world.EnableEventHub();
```

#### DisableEventHub

| Method |
| --- |
| void DisableEventHub() 关闭EventHub。 |

**Sample Code**

```
var world = new IECSWorld();
// 禁用事件模块
world.DisableEventHub();
```

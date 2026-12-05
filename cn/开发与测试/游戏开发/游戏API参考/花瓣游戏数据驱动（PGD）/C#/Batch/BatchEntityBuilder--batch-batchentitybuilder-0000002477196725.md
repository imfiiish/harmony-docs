---
title: "BatchEntityBuilder"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/batch-batchentitybuilder-0000002477196725
fileName: batch-batchentitybuilder-0000002477196725
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 花瓣游戏数据驱动（PGD） > C# > Batch"
updated: "2026-10-26 08:59:37"
---
# BatchEntityBuilder

| Class/Struct Info |
| --- |
| public sealed class BatchEntityBuilder 批量构造器用于预先设置一组组件和标签，然后一次性创建多个具有相同组件和标签的实体，从而提高性能。 |

#### Constructor Summary

| Constructor Name And Description |
| --- |
| [BatchEntityBuilder](#section6236112513117)(EcsWorldBase worldBase) 创建批量构造器。 |

#### Property Summary

| Name | Type | Description |
| --- | --- | --- |
| TotalComponentCount | int | 批量构造器中包含的组件种类数量。 |
| TotalTagCount | int | 批量构造器中包含的标签种类数量。 |

Sample Code

```
var world = new IECSWorld();
// 创建批量构造器
var batch = world.GetBatchBuilder();
// 添加批量指令
batch.AddComponent<PgdPosition>()
    .AddComponent(new PgdRotation(1, 2, 3, 4))
    .AddTag<TestTag>()
    .AddTags(ITags.Get<TestTag1, TestTag2>());
// 批量构造器中包含的组件种类数量
batch.TotalComponentCount; // 2
// 批量构造器中包含的标签种类数量
batch.TotalTagCount; // 2
```

#### Method Summary

| Qualifier and Type | Method Name and Description |
| --- | --- |
| string | [ToString](#section1031617010220)() 描述批量构造器信息。 |
| IEntity | [CreateEntity](#section16734104718101)() 创建一个新实体，自动分配ID，并自动添加批量构造器包含的组件和标签。 |
| IEntity | [CreateEntity](#section984654811017)(int id) 创建一个新实体，实体标识为指定id，并自动添加批量构造器包含的组件和标签。 |
| BatchEntityBuilder | [ResetBatch](#section527754919103)() 重置批量构造器，清除当前批量构造器中添加的组件和标签，重置原型。 |
| void | [ReleaseBatch](#section1667684931010)() 手动将批处理对象返回到对象池。 |
| ref T | [GetComponent<T>](#section1994184951010)() 获取批量构造器中设置的添加组件。 |
| BatchEntityBuilder | [AddComponent<T>](#section15323115011104)(in T component) 设置批量构造器的添加组件，并设置组件值。 |
| BatchEntityBuilder | [AddComponent<T>](#section146431150191014)() 设置批量构造器的添加组件，组件值为默认值。 |
| BatchEntityBuilder | [AddTag<T>](#section1795719509109)() 设置批量构造器的添加标签。 |
| BatchEntityBuilder | [AddTags](#section1832065131011)(in ITags iTags) 批量设置批量构造器的添加标签。 |
| BatchEntityBuilder | [Inactive](#section5693145120109)() 设置批量构造器添加非活跃标签。 |

#### Constructors

#### BatchEntityBuilder

| Constructor Name And Description |
| --- |
| void BatchEntityBuilder(EcsWorldBase worldBase) 创建批量构造器。 |

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| worldBase | EcsWorldBase | 世界。 |

**Sample Code**

```
var world = new IECSWorld();
// 创建批量构造器
var batch = new BatchEntityBuilder(world);
```

#### Methods

#### ToString

| Method |
| --- |
| string ToString() 描述批量构造器信息，打印的组件和标签名字均会带命名域。 |

**Return**

| Type | Description |
| --- | --- |
| string | 批量构造器信息。 |

**Sample Code**

```
var world = new IECSWorld();
// 创建批量构造器
var batch = new BatchEntityBuilder(world);
// 添加批量指令
batch.AddComponent<PgdPosition>()
    .AddComponent(new PgdRotation(1, 2, 3, 4))
    .AddTag<TestTag>()
    .AddTags(ITags.Get<TestTag1, TestTag2>());
// 打印批量构造器信息，带命名域。预设组件/标签命名域为"Pgd."，自定义组件/标签/共享组件根据实际情况而定
batch.ToString(); // "Components: [Pgd.PgdPosition, Pgd.PgdRotation], Tags: [TestTag, TestTag2]"
```

#### CreateEntity

| Method |
| --- |
| IEntity CreateEntity() 创建一个新实体，自动分配ID，并自动添加批量构造器包含的组件和标签。 |

**Return**

| Type | Description |
| --- | --- |
| IEntity | 实体。 |

**Sample Code**

```
var world = new IECSWorld();
// 创建批量构造器
var batch = new BatchEntityBuilder(world);
// 添加批量指令
batch.AddComponent<PgdPosition>()
    .AddComponent(new PgdRotation(1, 2, 3, 4))
    .AddTag<TestTag>()
    .AddTags(ITags.Get<TestTag1, TestTag2>());
// 通过批量构造器创建实体，自动分配id
var entity = batch.CreateEntity(); // 该实体拥有components: [PgdPosition, PgdRotation], tags: [Inactive, AliveTag]
```

#### CreateEntity

| Method |
| --- |
| IEntity CreateEntity(int id) 创建一个新实体，实体标识为指定id，并自动添加批量构造器包含的组件和标签。 |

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
// 创建批量构造器
var batch = new BatchEntityBuilder(world);
// 添加批量指令
batch.AddComponent<PgdPosition>()
    .AddComponent(new PgdRotation(1, 2, 3, 4))
    .AddTag<TestTag>()
    .AddTags(ITags.Get<TestTag1, TestTag2>());
// 通过批量构造器创建实体，指定id
var entity = batch.CreateEntity(1); // 该实体拥有components: [PgdPosition, PgdRotation], tags: [Inactive, AliveTag]
```

#### ResetBatch

| Method |
| --- |
| BatchEntityBuilder ResetBatch() 重置批量构造器，清除当前批量构造器中添加的组件和标签，重置原型。 支持链式调用。 |

**Return**

| Type | Description |
| --- | --- |
| BatchEntityBuilder | 批量构造器。 |

**Sample Code**

```
var world = new IECSWorld();
// 创建批量构造器
var batch = new BatchEntityBuilder(world);
// 添加批量指令
batch.AddComponent<PgdPosition>()
    .AddComponent(new PgdRotation(1, 2, 3, 4))
    .AddTag<TestTag>()
    .AddTags(ITags.Get<TestTag1, TestTag2>());
// 重置批量构造器你，清空所有组件和标签
batch.ResetBatch();
```

#### ReleaseBatch

| Method |
| --- |
| void ReleaseBatch() 手动将批处理对象返回到对象池。 |

**Sample Code**

```
var world = new IECSWorld();
// 创建批量构造器
var batch = new BatchEntityBuilder(world);
// 添加批量指令
batch.AddComponent<PgdPosition>()
    .AddComponent(new PgdRotation(1, 2, 3, 4))
    .AddTag<TestTag>()
    .AddTags(ITags.Get<TestTag1, TestTag2>());
// 回收批量构造器
batch.ReleaseBatch();
```

#### GetComponent<T>

| Method |
| --- |
| ref T GetComponent<T>() 获取批量构造器中设置的添加组件。 T为IComponent。 |

**Return**

| Type | Description |
| --- | --- |
| ref T | 添加组件的引用。 |

**Sample Code**

```
var world = new IECSWorld();
// 创建批量构造器
var batch = new BatchEntityBuilder(world);
// 添加批量指令
batch.AddComponent<PgdPosition>()
    .AddComponent(new PgdRotation(1, 2, 3, 4))
    .AddTag<TestTag>()
    .AddTags(ITags.Get<TestTag1, TestTag2>());
// 获取批量构造器里添加的组件，可以直接修改组件值
batch.GetComponent<PgdPosition>().x++; // 此时批量构造器中的PgdPosition值为(1,0,0)
```

#### AddComponent<T>

| Method |
| --- |
| BatchEntityBuilder AddComponent<T>(in T component) 设置批量构造器的添加组件，并设置组件值。 T为IComponent。支持链式调用。 |

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| component | T | 组件。 |

**Return**

| Type | Description |
| --- | --- |
| BatchEntityBuilder | 批量构造器。 |

**Sample Code**

```
var world = new IECSWorld();
// 创建批量构造器
var batch = new BatchEntityBuilder(world);
// 添加组件
batch.AddComponent(new PgdRotation(1, 2, 3, 4))
```

#### AddComponent<T>

| Method |
| --- |
| BatchEntityBuilder AddComponent<T>() 设置批量构造器的添加组件，组件值为默认值。 T为IComponent。支持链式调用。 |

**Return**

| Type | Description |
| --- | --- |
| BatchEntityBuilder | 批量构造器。 |

**Sample Code**

```
var world = new IECSWorld();
// 创建批量构造器
var batch = new BatchEntityBuilder(world);
// 添加组件，未输入组件值，则使用默认值
batch.AddComponent<PgdPosition>()
```

#### AddTag<T>

| Method |
| --- |
| BatchEntityBuilder AddTag<T>() 设置批量构造器的添加标签。 T为ITag。支持链式调用。 |

**Return**

| Type | Description |
| --- | --- |
| BatchEntityBuilder | 批量构造器。 |

**Sample Code**

```
var world = new IECSWorld();
// 创建批量构造器
var batch = new BatchEntityBuilder(world);
// 添加标签
batch.AddTag<TestTag>()
```

#### AddTags

| Method |
| --- |
| BatchEntityBuilder AddTags(in ITags iTags) 批量设置批量构造器的添加标签。 支持链式调用。 |

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| iTags | ITags | 添加标签集合。 |

**Return**

| Type | Description |
| --- | --- |
| BatchEntityBuilder | 批量构造器。 |

**Sample Code**

```
var world = new IECSWorld();
// 创建批量构造器
var batch = new BatchEntityBuilder(world);
// 添加多个标签
batch.AddTags(ITags.Get<TestTag1, TestTag2>());
```

#### Inactive

| Method |
| --- |
| BatchEntityBuilder Inactive() 设置批量构造器添加非活跃标签。 支持链式调用。 |

**Return**

| Type | Description |
| --- | --- |
| BatchEntityBuilder | 批量构造器。 |

**Sample Code**

```
var world = new IECSWorld();
// 创建批量构造器
var batch = new BatchEntityBuilder(world);
// 添加Inactive标签
batch.Inactive();
```

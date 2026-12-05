---
title: "PgdSystem / PgdSystem<T1, ...>"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/system-pgdsystem-0000002477714349
fileName: system-pgdsystem-0000002477714349
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 花瓣游戏数据驱动（PGD） > C# > System"
updated: "2026-10-26 08:59:38"
---
# PgdSystem / PgdSystem<T1, ...>

| Class/Struct Info |
| --- |
| public abstract class PgdSystem : QueryPgdSystemBase public abstract class PgdSystem<T1> : QueryPgdSystemBase(GenericComponent<T1>.Components)where T1 : struct, IComponent PgdSystem抽象类，开发者实现的系统需要继承该类，会自动创建查询体。 T为IComponent，最多支持10个泛型组件。 如果指定了组件类型，则会自动创建指定查询组件的查询体，否则自动创建的查询体默认匹配所有实体。 |

#### Property Summary

| Name | Type | Description |
| --- | --- | --- |
| MatchedEntityCount | int | 系统查询匹配的实体数量。 |
| RequiredComponents | IComponents | 系统查询的组件类型。 |
| CommandQueue | CommandQueue | protected属性。 系统的指令队列。 |
| Tick | UpdateTick | 记录时间和时间差。 |
| ParentCollection | PgdSystemCollection | 所属系统集合。 |
| Activated | bool | 活跃标志。 |
| Id | int | 系统标识。 |
| SystemName | string | virtual属性。 系统名称。 |
| PgdSystemMonitor | PgdSystemMonitor | 系统性能监控器。 |
| Timer | PgdTimer | 系统定时器。 |

#### Method Summary

| Qualifier and Type | Method Name and Description |
| --- | --- |
| IQuery / IQuery<T1, ...> | [GetQuery](#section1031617010220)() 获取系统的查询体，未指定查询组件的查询体默认匹配所有实体。 |
| PgdSystem/PgdSystem<T1, ...> | [SetTickRate](#section1838411283427)(int rate) 设置系统/系统集合调度频率定时器，支持链式调用。 |
| PgdSystem/PgdSystem<T1, ...> | [SetTickInterval](#section12429152934217)(double interval) 设置系统/系统集合调度间隔定时器，支持链式调用。 |
| PgdSystem/PgdSystem<T1, ...> | [SetTimer](#section176703024217)(PgdTimer timer) 设置系统/系统集合定时器，模式以入参定时器为准，支持链式调用。 |
| void | [PauseTimer](#section78242038274)(bool pause = true) 暂停系统定时器，暂停后定时器不更新。 |
| int | [MoveToCollection](#section184057391373)(PgdSystemCollection targetCollection, int index) 将当前System移动到指定的目标系统集合中的指定位置。 |
| string | [ToString](#section174781735164518)() 返回PgdSystem信息字符串，打印的组件和标签名字均会带命名域。 |

#### Delegate Summary

| Name | Description |
| --- | --- |
| void OnAddWorld(IECSWorld world) | 添加World时触发。 |
| void OnRemoveWorld(IECSWorld world) | 移除World时触发。 |
| void OnUpdateCollectionBegin() | 系统集合更新前调用。 |
| void OnUpdateCollectionEnd() | 系统集合更新后调用。 |
| void OnUpdate() | 抽象方法。 系统更新时调用时必须实现。 |

Sample Code

```
// 定义一个PgdSystem
public class MyPgdSystem : PgdSystem
{
    /*可以自定义成员变量*/

    public MyPgdSystem()
    {
        /*构造函数逻辑*/
    }
    // 注册时调用
    protected internal override void OnAddWorld(IECSWorld world)
    {
        /*被添加进World时逻辑*/
    }
    // 被移除时调用
    protected internal override void OnRemoveWorld(IECSWorld world)
    {
        /*被从World移除时逻辑*/
    }
    // 在更新开始前调用
    protected internal override void OnUpdateCollectionBegin()
    {
        /*更新前逻辑*/
    }
    // 在更新完成后调用
    protected internal override void OnUpdateCollectionEnd()
    {
        /*更新后逻辑*/
    }
    // 更新时调用，必须实现
    protected override void OnUpdate()
    {
        /*更新逻辑*/
    }
}

// 创建系统
var system = new MyPgdSystem();
```

#### Methods

#### GetQuery

| Method |
| --- |
| Query GetQuery() / IQuery<T1, ...> GetQuery() 获取系统的查询体，未指定查询组件的查询体默认匹配所有实体。 |

**Return**

| Type | Description |
| --- | --- |
| IQuery / IQuery<T1, ...> | 查询体。 T为IComponent。 |

**Sample Code**

```
// 定义一个PgdSystem
public class MoveSystem : PgdSystem<PgdPosition>
{
    protected override void OnUpdate()
    {
        // 获取系统默认查询体，类型与系统定义一致，此处为IQuery<PgdPosition>
        var query = GetQuery();
    }
}
```

#### SetTickRate

| Method |
| --- |
| PgdSystem/PgdSystem<T1, ...> SetTickRate(int rate) 设置系统/系统集合调度频率定时器，支持链式调用。 单位：帧/次。 |

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| rate | int | 调度速度。 |

**Return**

| Type | Description |
| --- | --- |
| PgdSystem/PgdSystem<T1, ...> | 系统。 |

**Sample Code**

```
// 创建系统，并且设置更新频率
var moveSystem = new MoveSystem().SetTickRate(2); // 每2帧更新该系统
```

#### SetTickInterval

| Method |
| --- |
| PgdSystem/PgdSystem<T1, ...> SetTickInterval(double interval) 设置系统/系统集合调度间隔定时器，支持链式调用。 单位：秒。 |

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| interval | double | 调度间隔。 |

**Return**

| Type | Description |
| --- | --- |
| PgdSystem/PgdSystem<T1, ...> | 系统。 |

**Sample Code**

```
// 创建系统，并且设置更新间隔
var moveSystem = new MoveSystem().SetTickInterval(0.033); // 每0.033秒更新该系统
```

#### SetTimer

| Method |
| --- |
| PgdSystem/PgdSystem<T1, ...> SetTimer(PgdTimer timer) 设置系统/系统集合定时器，模式以入参定时器为准，支持链式调用。 |

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| timer | PgdTimer | 系统定时器。 |

**Return**

| Type | Description |
| --- | --- |
| PgdSystem/PgdSystem<T1, ...> | 系统。 |

**Sample Code**

```
var timer1 = new PgdTimer(2); // 每2帧计一次的timer
// 设置timer
var moveSystem = new MoveSystem().SetTimer(timer1); // 每2帧更新该系统
```

#### PauseTimer

| Method |
| --- |
| void PauseTimer(bool pause = true) 暂停系统定时器，暂停后定时器不更新。 若暂停时定时器激活状态为false，则该定时器所属系统也不会更新。 |

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| pause | bool | 是否暂停定时器： true：暂停定时器。false：开启定时器。 默认值为true。 |

**Sample Code**

```
var system = new TestSystem("TestSystem").SetTickInterval(0.033);
// 暂停定时器
system.PauseTimer();
// 再次启动定时器
system.PauseTimer(false);
```

#### MoveToCollection

| Method |
| --- |
| int MoveToCollection(PgdSystemCollection targetCollection, int index) 将当前System移动到指定的目标系统集合中的指定位置。 |

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| targetCollection | PgdSystemCollection | 目标系统集合。 |
| index | int | 目标移动位置。 |

**Return**

| Type | Description |
| --- | --- |
| int | 最终移动位置。 |

**Sample Code**

```
var system1 = new TestSystem("TestSystem1");
var collection1 = new TestCollection("TestCollection1");
var collection2 = new TestCollection("TestCollection2");
collection2.Add(system1);
// 移动到新系统集合
system1.MoveToCollection(collection2, 0);
```

#### ToString

| Method |
| --- |
| string ToString() 返回PgdSystem信息字符串，打印的组件和标签名字均会带命名域。 |

**Return**

| Type | Description |
| --- | --- |
| string | PgdSystem集合信息。 |

**Sample Code**

```
// 定义一个system
public class MoveSystem : PgdSystem<PgdPosition>
{
    protected override void OnUpdate()
    {
        /*更新逻辑*/
    }
}

var system = new MoveSystem();
// 打印PgdSystem信息。预设组件/标签命名域为"Pgd."，自定义组件/标签/共享组件根据实际情况而定
system.ToString(); // "SystemName: MoveSystem, Components: [Pgd.PgdPosition]"
```

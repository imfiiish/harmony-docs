---
title: "PgdSystemCollection"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/system-pgdsystemcollection-0000002444434470
fileName: system-pgdsystemcollection-0000002444434470
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 花瓣游戏数据驱动（PGD） > C# > System"
updated: "2026-10-26 08:59:37"
---
# PgdSystemCollection

| Class/Struct Info |
| --- |
| public class PgdSystemCollection : PgdSystemBase, IEnumerable PgdSystem的容器，继承IEnumerable和PgdSystemBase，存储和管理一组PgdSystem，通过Update更新这一组PgdSystem。 |

#### Constructor Summary

| Constructor Name And Description |
| --- |
| [PgdSystemCollection](#section6236112513117)() 创建默认PgdSystem集合。 |
| [PgdSystemCollection](#section457711525814)(string name) 创建指定名称的PgdSystem集合。 |

#### Property Summary

| Name | Type | Description |
| --- | --- | --- |
| SystemName | string | PgdSystem集合名称。 |
| EnablePerfMonitoring | bool | 启用性能监控标志。 |
| ChildSystems | ReadOnlyList<PgdSystemBase> | 子系统(集合)列表，用于存储PgdSystem。 |
| World | IECSWorld | 系统集合所属World。 |
| Tick | UpdateTick | 记录时间和时间差。 |
| ParentCollection | PgdSystemCollection | 所属系统集合。 |
| Activated | bool | 活跃标志。 |
| Id | int | 系统标识。 |
| PgdSystemMonitor | PgdSystemMonitor | 系统性能监控器。 |
| Timer | PgdTimer | 系统定时器。 |

#### Method Summary

| Qualifier and Type | Method Name and Description |
| --- | --- |
| string | [ToString](#section1031617010220)() 返回PgdSystem集合信息字符串。 |
| ReadOnlyListEnumerator<PgdSystemBase> | [GetEnumerator](#section3555311575)() 获取PgdSystem列表枚举器。 |
| bool | [IsPgdSystemManager](#section3555311575)(PgdSystemBase system) 判断本Collection是否为指定系统对应的PgdSystemManager。 |
| void | [Add](#section1491711345711)(PgdSystemBase system) 添加系统。 |
| void | [Insert](#section937411359714)(int index, PgdSystemBase system) 在指定位置插入系统。 |
| void | [Remove](#section178672352071)(PgdSystemBase system) 移除系统。 |
| void | [UpdateName](#section53311362071)(string systemName) 设置新的系统集合名称。 |
| PgdSystemCollection | [FindCollection](#section106842362076)(string systemName, bool recursive) 查找指定名称的系统集合。 |
| T | [FindSystem<T>](#section11841237073)(bool recursive) 查找指定类型的系统集合。 |
| PgdSystemCollection | [SetTickRate](#section1347014374720)(int rate) 设置系统/系统集合调度频率定时器，支持链式调用。 |
| PgdSystemCollection | [SetTickInterval](#section796019372720)(double interval) 设置系统/系统集合调度间隔定时器，支持链式调用。 |
| PgdSystemCollection | [SetTimer](#section15403143810714)(PgdTimer timer) 设置系统/系统集合定时器，模式以入参定时器为准，支持链式调用。 |
| void | [PauseTimer](#section78242038274)(bool pause = true) 暂停系统定时器，暂停后定时器不更新。 |
| int | [MoveToCollection](#section184057391373)(PgdSystemCollection targetCollection, int index) 将当前System移动到指定的目标系统集合中的指定位置。 |

#### Delegate Summary

| Name | Description |
| --- | --- |
| void OnAddWorld(IECSWorld world) | 添加World时触发。 |
| void OnRemoveWorld(IECSWorld world) | 移除World时触发。 |
| void OnUpdateCollectionBegin() | 系统集合更新前调用。 |
| void OnUpdateCollectionEnd() | 系统集合更新后调用。 |

Sample Code

```
// 定义一个PgdSystemCollection
public class TestCollection : PgdSystemCollection
{
    /*可以自定义成员变量*/

    public TestCollection()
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
}
```

#### Constructors

#### PgdSystemCollection

| Constructor Name And Description |
| --- |
| void PgdSystemCollection() 创建默认PgdSystem集合。 |

**Sample Code**

```
// 创建一个PgdSystemCollection
var collection = new TestCollection();
```

#### PgdSystemCollection

| Constructor Name And Description |
| --- |
| void PgdSystemCollection(string name) 创建指定名称的PgdSystem集合。 |

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| name | string | PgdSystem集合名称。 |

**Sample Code**

```
// 创建一个PgdSystemCollection，并设置名字
var collection = new TestCollection("TestCollection");
```

#### Methods

#### ToString

| Method |
| --- |
| string ToString() 返回PgdSystem集合信息字符串。 |

**Return**

| Type | Description |
| --- | --- |
| string | PgdSystem集合信息。 |

**Sample Code**

```
var collection = new TestCollection("TestCollection");
// 打印PgdSystemCollection信息
collection.ToString(); // "SystemName: {TestCollection}, ChildSystemsCount: {0}"
```

#### GetEnumerator

| Method |
| --- |
| ReadOnlyListEnumerator<PgdSystemBase> GetEnumerator() 获取PgdSystem列表枚举器。 |

**Return**

| Type | Description |
| --- | --- |
| ReadOnlyListEnumerator<PgdSystemBase> | PgdSystem列表枚举器。 |

**Sample Code**

```
var collection = new TestCollection("TestCollection");
// foreach自动调用GetEnumerator()，遍历集合中所有System
foreach (var system in collection)
{
    /*处理逻辑*/
}
```

#### IsPgdSystemManager

| Method |
| --- |
| bool IsPgdSystemManager(PgdSystemBase system) 判断本Collection是否为输入系统/系统集合的父PgdSystemCollection。 |

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| system | PgdSystemBase | 系统/系统集合。 |

**Return**

| Type | Description |
| --- | --- |
| bool | true：表示指定系统是被本集合管理且本集合为World的根系统集合。false：表示指定系统不是被本集合管理或本集合不是World的根系统。 |

**Sample Code**

```
var collection = new TestCollection("TestCollection");
var system1 = new TestSystem1();
collection.Add(system1);
var system2 = new TestSystem2();
// 判断本Collection是否为输入系统/系统集合的父PgdSystemCollection
collection.IsPgdSystemManager(system1); // true
collection.IsPgdSystemManager(system2); // false
```

#### Add

| Method |
| --- |
| void Add(PgdSystemBase system) 添加系统。 |

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| system | PgdSystemBase | 系统。 |

**Sample Code**

```
var collection = new TestCollection("TestCollection");
var system1 = new TestSystem1();
// 添加子系统/系统集合
collection.Add(system1);
```

#### Insert

| Method |
| --- |
| void Insert(int index, PgdSystemBase system) 在指定位置插入系统。 |

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| index | int | 索引位置。 |
| system | PgdSystemBase | 系统。 |

**Sample Code**

```
var collection = new TestCollection("TestCollection");
var system1 = new TestSystem1();
var system2 = new TestSystem2();
collection.Add(system1);
// 在指定位置添加子系统/系统集合
collection.Insert(0, system2); // 此时collection中的顺序为：system2  system1
// 系统/系统集合顺序决定更新执行的先后顺序
```

#### Remove

| Method |
| --- |
| void Remove(PgdSystemBase system) 移除系统。 |

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| system | PgdSystemBase | 系统。 |

**Sample Code**

```
var collection = new TestCollection("TestCollection");
var system1 = new TestSystem1();
collection.Add(system1);
// 移除系统/系统集合
collection.Remove(system1);
```

#### UpdateName

| Method |
| --- |
| void UpdateName(string systemName) 设置新的系统集合名称。 |

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| systemName | string | 系统名称。 |

**Sample Code**

```
var collection = new TestCollection("TestCollection");
// 重命名
collection.UpdateName("NewTestCollection");
```

#### FindCollection

| Method |
| --- |
| PgdSystemCollection FindCollection(string systemName, bool recursive) 查找指定名称的系统集合。 |

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| systemName | string | 系统名称。 |
| recursive | bool | 递归标志： recursive为true，则会递归查找集合所有子系统。recursive为false，则不会递归其子系统。 |

**Return**

| Type | Description |
| --- | --- |
| PgdSystemCollection | 系统集合。 |

**Sample Code**

```
var collection1 = new TestCollection("TestCollection1");
var collection2 = new TestCollection("TestCollection2");
var collection3 = new TestCollection("TestCollection3");
collection1.Add(collection2);
collection2.Add(collection3);
// 查找目标PgdSystemCollection，recursive为false，则不会递归查找子系统集合的子系统集合
collection1.FindCollection("TestCollection3", false); // null
// recursive为true，则会递归查找子系统集合的子系统集合
collection1.FindCollection("TestCollection3", true); // 返回collection3
```

#### FindSystem<T>

| Method |
| --- |
| T FindSystem<T>(bool recursive) 查找指定类型的系统集合。 T为PgdSystemBase。 |

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| recursive | bool | 递归标志： recursive为true，则会递归查找集合所有子系统集合。recursive为false，则不会递归其子系统集合。 |

**Return**

| Type | Description |
| --- | --- |
| T | 指定类型系统。 |

**Sample Code**

```
var collection1 = new TestCollection("TestCollection1");
var collection2 = new TestCollection("TestCollection2");
var moveSystem = new MoveSystem();
collection1.Add(collection2);
collection2.Add(moveSystem);
// 查找目标PgdSystem，recursive为false，则不会递归查找子系统集合的子系统
collection1.FindSystem<MoveSystem>(false); // null
// recursive为true，则会递归查找子系统集合的子系统
collection1.FindSystem<MoveSystem>(true); // 返回moveSystem
```

#### SetTickRate

| Method |
| --- |
| PgdSystemCollection SetTickRate(int rate) 设置系统/系统集合调度频率定时器，支持链式调用。 单位：帧/次。 |

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| rate | int | 调度速度。 |

**Return**

| Type | Description |
| --- | --- |
| PgdSystemCollection | 系统集合。 |

**Sample Code**

```
// 创建系统集合，并且设置更新频率
var collection1 = new TestCollection("TestCollection1").SetTickRate(2); // 每2帧更新该集合里的所有系统/系统集合
```

#### SetTickInterval

| Method |
| --- |
| PgdSystemCollection SetTickInterval(double interval) 设置系统/系统集合调度间隔定时器，支持链式调用。 单位：秒。 |

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| interval | double | 调度间隔。 |

**Return**

| Type | Description |
| --- | --- |
| PgdSystemCollection | 系统集合。 |

**Sample Code**

```
// 创建系统集合，并且设置更新间隔
var collection1 = new TestCollection("TestCollection1").SetTickInterval(0.033); // 每0.033秒更新该集合里的所有系统/系统集合
```

#### SetTimer

| Method |
| --- |
| PgdSystemCollection SetTimer(PgdTimer timer) 设置系统/系统集合定时器，模式以入参定时器为准，支持链式调用。 |

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| timer | PgdTimer | 系统定时器。 |

**Return**

| Type | Description |
| --- | --- |
| PgdSystemCollection | 系统集合。 |

**Sample Code**

```
var timer1 = new PgdTimer(2); // 每2帧计一次的timer
// 设置timer
var collection1 = new TestCollection("TestCollection1").SetTimer(timer1); // 每2帧更新该集合里的所有系统/系统集合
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
var collection1 = new TestCollection("TestCollection1").SetTickInterval(0.033);
// 暂停定时器
collection1.PauseTimer();
// 再次启动定时器
collection1.PauseTimer(false);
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
var collection1 = new TestCollection("TestCollection1");
var collection2 = new TestCollection("TestCollection2");
var collection3 = new TestCollection("TestCollection3");
collection2.Add(collection1);
// 移动到新系统集合
collection1.MoveToCollection(collection3, 0);
```

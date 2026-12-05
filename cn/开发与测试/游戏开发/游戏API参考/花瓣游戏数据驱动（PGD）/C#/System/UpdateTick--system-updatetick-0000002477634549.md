---
title: "UpdateTick"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/system-updatetick-0000002477634549
fileName: system-updatetick-0000002477634549
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 花瓣游戏数据驱动（PGD） > C# > System"
updated: "2026-10-26 08:59:38"
---
# UpdateTick

| Class/Struct Info |
| --- |
| public readonly struct UpdateTick 记录时间和时间差的结构体。 |

#### Constructor Summary

| Constructor Name And Description |
| --- |
| [UpdateTick](#section6236112513117)(float deltaTime, float time) 创建更新时间信息。 |

#### Property Summary

| Name | Type | Description |
| --- | --- | --- |
| DeltaTime | float | 系统集合距离上次更新的时间差。 单位：秒。 |
| Time | float | 当前帧开始的时间。 单位：秒。 |

Sample Code

```
// 定义一个PgdSystem
public class MoveSystem : PgdSystem<PgdPosition, Speed>
{
    protected override void OnUpdate()
    {
        GetQuery((ref PgdPosition pos, ref Speed speed, IEntity entity) => 
        {
            // 系统有UpdateTick成员，值为每次World更新时的输入
            pos.x += speed.x * Tick.DeltaTime;
            pos.z = Tick.Time;
        })
    }
}
```

#### Method Summary

| Qualifier and Type | Method Name and Description |
| --- | --- |
| string | [ToString](#section1031617010220)() 返回系统时间信息字符串。 |

#### Constructors

#### UpdateTick

| Constructor Name And Description |
| --- |
| UpdateTick(float deltaTime, float time) 创建更新时间信息。 |

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| deltaTime | float | 距离上一次更新的时间差。 |
| time | float | 当前时间。 |

**Sample Code**

```
// 创建更新时间信息
var updateTick = new UpdateTick(0.033, 1);
```

#### Methods

#### ToString

| Method |
| --- |
| string ToString() 返回系统时间信息字符串。 |

**Return**

| Type | Description |
| --- | --- |
| string | 时间信息。 |

**Sample Code**

```
// 创建更新时间信息
var updateTick = new UpdateTick(0.033, 1);
// 打印时间差信息
updateTick.ToString(); // "Update tick, deltaTime: {0.033}"
```

---
title: "PgdPosition"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/component-pgdposition-0000002433846100
fileName: component-pgdposition-0000002433846100
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 花瓣游戏数据驱动（PGD） > C# > Component"
updated: "2026-10-26 08:59:38"
---
# PgdPosition

| Class/Struct Info |
| --- |
| public struct PgdPosition : IComponent, IEquatable<PgdPosition> 预设位置组件，继承了IComponent。 |

#### Constructor Summary

| Constructor Name And Description |
| --- |
| [PgdPosition](#section1031617010220)(float x, float y, float z) 设置位置的三维分量。 由于三个分量和vec3共享内存，因此等于设置了vec3。 |

#### Property Summary

| Name | Type | Description |
| --- | --- | --- |
| vec3 | Vector3 | 三维向量表达的位置。 |
| x | float | 位置的x轴分量。 |
| y | float | 位置的y轴分量。 |
| z | float | 位置的z轴分量。 |

#### Method Summary

| Qualifier and Type | Method Name and Description |
| --- | --- |
| string | [ToString](#section20401753101519)() 将位置的三维分量以字符串形式返回。 |
| bool | [operator !=](#section293254181512)(in PgdPosition pos1, in PgdPosition pos2) 不等于操作符重载，判断两个PgdPosition是否不相等。 |
| bool | [operator ==](#section1458010554152)(in PgdPosition pos1, in PgdPosition pos2) 等于操作符重载，判断两个PgdPosition是否相等。 |
| bool | [Equals](#section735019561158)(PgdPosition pos) 判断当前PgdPosition与输入的PgdPosition是否相等。 |

#### Constructors

#### PgdPosition

| Constructor Name And Description |
| --- |
| void PgdPosition(float x, float y, float z) 设置位置的三维分量。 由于三个分量和vec3共享内存，因此等于设置了vec3。 |

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| x | float | 位置的x轴分量。 |
| y | float | 位置的y轴分量。 |
| z | float | 位置的z轴分量。 |

Sample Code

```
// 创建PgdPosition组件
var pos1 = new PgdPosition(1, 1, 1);
// 没有输入则为默认值，即x=0, y=0, z=0
var pos2 = new PgdPosition();
```

#### Methods

#### ToString

| Method |
| --- |
| string ToString() 将位置的三维分量以字符串形式返回。 |

**Return**

| Type | Description |
| --- | --- |
| string | 位置的三维分量。 |

Sample Code

```
// 创建PgdPosition组件
var pos1 = new PgdPosition(1, 1, 1);
// 打印PgdPosition信息
pos1.ToString(); // "x: 1.000, y: 1.000, z: 1.000"
```

#### operator !=

| Method |
| --- |
| bool operator !=(in PgdPosition pos1, in PgdPosition pos2) 不等于操作符重载，判断两个PgdPosition是否不相等。 |

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| pos1 | PgdPosition | 位置组件1。 |
| pos2 | PgdPosition | 位置组件2。 |

**Return**

| Type | Description |
| --- | --- |
| bool | true：表示两个位置组件的值不相等。false：表示两个位置组件的值相等。 |

Sample Code

```
// 不等于比较
new PgdPosition() != new PgdPosition(1,0,0); // true
new PgdPosition() != new PgdPosition(0,0,0); // false
```

#### operator ==

| Method |
| --- |
| bool operator ==(in PgdPosition pos1, in PgdPosition pos2) 等于操作符重载，判断两个PgdPosition是否相等。 |

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| pos1 | PgdPosition | 位置组件1。 |
| pos2 | PgdPosition | 位置组件2。 |

**Return**

| Type | Description |
| --- | --- |
| bool | true：表示两个位置组件的值相等。false：表示两个位置组件的值不相等。 |

Sample Code

```
// 等于比较
new PgdPosition() == new PgdPosition(1,0,0); // false
new PgdPosition() == new PgdPosition(0,0,0); // true
```

#### Equals

| Method |
| --- |
| bool Equals(PgdPosition pos) 判断当前PgdPosition与输入的PgdPosition是否相等。 |

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| pos | PgdPosition | 位置组件。 |

**Return**

| Type | Description |
| --- | --- |
| bool | true：表示当前位置组件与输入的位置组件的值相等。false：表示当前位置组件与输入的位置组件的值不相等。 |

**Sample Code**

```
// 等于比较
new PgdPosition().Equals(new PgdPosition(1,0,0)); // false
new PgdPosition().Equals(new PgdPosition(0,0,0)); // true
```

---
title: "PgdScale"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/component-pgdscale-0000002434005928
fileName: component-pgdscale-0000002434005928
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 花瓣游戏数据驱动（PGD） > C# > Component"
updated: "2026-10-26 08:59:39"
---
# PgdScale

| Class/Struct Info |
| --- |
| public struct PgdScale : IComponent, IEquatable<PgdScale> 预设缩放组件，继承了IComponent。 |

#### Constructor Summary

| Constructor Name And Description |
| --- |
| [PgdScale](#section1031617010220)(float x, float y, float z) 设置表示缩放的三维分量，由于三个分量和vec3共享内存，因此等于设置了vec3。 |

#### Property Summary

| Name | Type | Description |
| --- | --- | --- |
| vec3 | Vector3 | 三维向量表达的缩放。 |
| x | float | 缩放的x轴分量。 |
| y | float | 缩放的y轴分量。 |
| z | float | 缩放的z轴分量。 |

#### Method Summary

| Qualifier and Type | Method Name and Description |
| --- | --- |
| string | [ToString](#section20401753101519)() 将缩放的三维分量以字符串形式返回。 |
| bool | [operator !=](#section293254181512)(in PgdScale scl1, in PgdScale scl2) 不等于操作符重载，判断两个PgdScale 是否不相等。 |
| bool | [operator ==](#section1458010554152)(in PgdScale scl1, in PgdScale scl2) 等于操作符重载，判断两个PgdScale 是否相等。 |
| bool | [Equals](#section735019561158)(PgdScale scl) 判断当前PgdScale与输入的PgdScale是否相等。 |

#### Constructors

#### PgdScale

| Constructor Name And Description |
| --- |
| PgdScale(float x, float y, float z) 设置表示缩放的三维分量。 由于三个分量和vec3共享内存，因此等于设置了vec3。 |

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| x | float | 缩放的x分量。 |
| y | float | 缩放的y分量。 |
| z | float | 缩放的z分量。 |

**Sample Code**

```
// 创建PgdScale组件
var scl1 = new PgdScale(1, 1, 1);
// 没有输入则为默认值，即x=0, y=0, z=0
var scl2 = new PgdScale();
```

#### Methods

#### ToString

| Method |
| --- |
| string ToString() 将缩放的三维分量以字符串形式返回。 |

**Return**

| Type | Description |
| --- | --- |
| string | 缩放的三维分量。 |

**Sample Code**

```
// 打印PgdScale信息
new PgdScale(7, 11, 13).ToString(); // "x: 7.000, y: 11.000, z: 13.000"
```

#### operator !=

| Method |
| --- |
| bool operator !=(in PgdScale scl1, in PgdScale scl2) 不等于操作符重载，判断两个PgdScale是否不相等。 |

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| scl1 | PgdScale | 缩放组件1。 |
| scl2 | PgdScale | 缩放组件2。 |

**Return**

| Type | Description |
| --- | --- |
| bool | true：表示两个缩放组件的值不相等。false：表示两个缩放组件的值相等。 |

**Sample Code**

```
// 不等于比较
new PgdScale() != new PgdScale(1,0,0); // true
new PgdScale() != new PgdScale(0,0,0); // false
```

#### operator ==

| Method |
| --- |
| bool operator ==(in PgdScale scl1, in PgdScale scl2) 等于操作符重载，判断两个PgdScale是否相等。 |

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| scl1 | PgdScale | 缩放组件1。 |
| scl2 | PgdScale | 缩放组件2。 |

**Return**

| Type | Description |
| --- | --- |
| bool | true：表示两个缩放组件的值相等。false：表示两个缩放组件的值不相等。 |

**Sample Code**

```
// 等于比较
new PgdScale() == new PgdScale(1,0,0); // false
new PgdScale() == new PgdScale(0,0,0); // true
```

#### Equals

| Method |
| --- |
| bool Equals(PgdScale scl) 判断当前PgdScale与输入的PgdScale是否相等。 |

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| scl | PgdScale | 缩放组件。 |

**Return**

| Type | Description |
| --- | --- |
| bool | true：表示当前缩放组件与输入的缩放组件的值相等。false：表示当前缩放组件与输入的缩放组件的值不相等。 |

**Sample Code**

```
// 等于比较
new PgdScale() == new PgdScale(1,0,0); // false
new PgdScale() == new PgdScale(0,0,0); // true
```

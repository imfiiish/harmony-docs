---
title: "AREngine_ARSemanticDensePointData"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arengine-struct-arsemanticdensepointdata
fileName: arengine-struct-arsemanticdensepointdata
lang: cn
section: "指南与API参考 > API参考 > 图形 > AR Engine（AR引擎服务） > C API > 头文件和结构体 > 结构体"
updated: "2026-11-30 07:15:37"
---
# AREngine_ARSemanticDensePointData

#### 概述

高精几何重建对象的稠密点云数据。

作为[HMS_AREngine_ARSemanticDense_AcquirePointData](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arengine-capi-arengine#hms_arengine_arsemanticdense_acquirepointdata)接口输入。

**起始版本：** 6.0.0(20)

**相关模块：** [AR Engine](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arengine-capi-arengine)

**所在头文件：** [ar_engine_core.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arengine-header-file)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| int32_t [id](#id) | 当前点的ID。 |
| float [x](#x) | 当前点的X坐标。 |
| float [y](#y) | 当前点的Y坐标。 |
| float [z](#z) | 当前点的Z坐标。 |
| int32_t [r](#r) | 当前点的颜色，RGBA表示，这里是R的值，值是0~255的整数。 |
| int32_t [g](#g) | 当前点的颜色，RGBA表示，这里是G的值，值是0~255的整数。 |
| int32_t [b](#b) | 当前点的颜色，RGBA表示，这里是B的值，值是0~255的整数。 |
| int32_t [a](#a) | 当前点的颜色，RGBA表示，这里是A的值，值是0~100的整数。 |
| float [confidence](#confidence) | 当前点的置信度。 |

#### 结构体成员变量说明

#### id

```
int32_t AREngine_ARSemanticDensePointData::id
```

**描述**

当前点的ID。

#### x

```
float AREngine_ARSemanticDensePointData::x
```

**描述**

当前点的X坐标。

#### y

```
float AREngine_ARSemanticDensePointData::y
```

**描述**

当前点的Y坐标。

#### z

```
float AREngine_ARSemanticDensePointData::z
```

**描述**

当前点的Z坐标。

#### r

```
int32_t AREngine_ARSemanticDensePointData::r
```

**描述**

当前点的颜色，RGBA表示，这里是R的值。

#### g

```
int32_t AREngine_ARSemanticDensePointData::g
```

**描述**

当前点的颜色，RGBA表示，这里是G的值。

#### b

```
int32_t AREngine_ARSemanticDensePointData::b
```

**描述**

当前点的颜色，RGBA表示，这里是B的值。

#### a

```
int32_t AREngine_ARSemanticDensePointData::a
```

**描述**

当前点的颜色，RGBA表示，这里是A的值。

#### confidence

```
float AREngine_ARSemanticDensePointData::confidence
```

**描述**

当前点的置信度。

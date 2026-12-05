---
title: "AREngine_ARSemanticDenseCubeData"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arengine-struct-arsemanticdensecubedata
fileName: arengine-struct-arsemanticdensecubedata
lang: cn
section: "指南与API参考 > API参考 > 图形 > AR Engine（AR引擎服务） > C API > 头文件和结构体 > 结构体"
updated: "2026-11-30 07:15:37"
---
# AREngine_ARSemanticDenseCubeData

#### 概述

高精几何重建对象的立方体数据。

作为[HMS_AREngine_ARSemanticDense_AcquireCubeData](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arengine-capi-arengine#hms_arengine_arsemanticdense_acquirecubedata)接口输入。

**起始版本：** 6.0.0(20)

**相关模块：** [AR Engine](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arengine-capi-arengine)

**所在头文件：** [ar_engine_core.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arengine-header-file)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| int32_t [id](#id) | 当前立方体的ID。 |
| int32_t [vertexSize](#vertexsize) | 当前立方体的顶点大小。 |
| float* [vertexData](#vertexdata) | 当前立方体的顶点数据。 对应立方体的8个顶点。索引从立方体后表面开始，按逆时针方向排列。 |
| float [confidence](#confidence) | 当前立方体的置信度。 |
| AREngine_ARSemanticPlaneLabel [label](#label) | 当前立方体的语义标签。 参见[AREngine_ARSemanticPlaneLabel](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arengine-capi-arengine#arengine_arsemanticplanelabel)。 |

#### 结构体成员变量说明

#### id

```
int32_t AREngine_ARSemanticDenseCubeData::id
```

**描述**

当前立方体的ID。

#### vertexSize

```
int32_t AREngine_ARSemanticDenseCubeData::vertexSize
```

**描述**

当前立方体的顶点大小。

#### vertexData

```
float* AREngine_ARSemanticDenseCubeData::vertexData
```

**描述**

当前立方体的顶点数据。

#### confidence

```
float AREngine_ARSemanticDenseCubeData::confidence
```

**描述**

当前立方体的置信度。

#### label

```
AREngine_ARSemanticPlaneLabel AREngine_ARSemanticDenseCubeData::label
```

**描述**

当前立方体的语义标签。

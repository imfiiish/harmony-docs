---
title: "潜水"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/health-diving
fileName: health-diving
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > Health Service Kit（运动健康服务） > 应用开发 > Phone/Tablet应用开发 > 开放数据类型 > 锻炼记录数据"
updated: "2026-11-30 07:09:30"
---
# 潜水

#### 自由潜水

#### 自由潜水相关锻炼记录类型如下：

| **锻炼记录子类型常量** | **描述** | 数据来源 |
| --- | --- | --- |
| [exerciseSequenceHelper.diving.EXERCISE_TYPE](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-exercisesequencehelper#常量-8) | 自由潜水 | 部分专业手表 |

#### 自由潜水关联的统计数据说明

- 字段定义：exerciseSequenceHelper.diving.SummaryFields

| **字段**列表 | 描述 | **类型** | 可选/必选 |
| --- | --- | --- | --- |
| divingFeature | 自由潜水特征数据 | [DivingFeature](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#divingfeature) | M |
| location | 位置统计 | [LocationSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#locationsummary) | O |
| divingDepth | 潜水深度统计 | [DivingDepthSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#divingdepthsummary) | O |
| waterTemperature | 水温统计 | [WaterTemperatureSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#watertemperaturesummary) | O |

#### 自由潜水关联的明细数据说明

- 字段定义：exerciseSequenceHelper.diving.DetailFields

| **字段**列表 | 描述 | **类型** | 可选/必选 |
| --- | --- | --- | --- |
| divingDepth | 潜水深度详情 | [DivingDepth](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#divingdepth)[] | O |
| waterTemperature | 水温详情 | [WaterTemperature](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#watertemperature)[] | O |

#### 水肺潜水

#### 水肺潜水相关锻炼记录类型如下：

| **锻炼记录子类型常量** | **描述** | 数据来源 |
| --- | --- | --- |
| [exerciseSequenceHelper.scubaDiving.EXERCISE_TYPE](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-exercisesequencehelper#常量-23) | 水肺潜水 | 部分专业手表 |

#### 水肺潜水关联的统计数据说明

- 字段定义：exerciseSequenceHelper.scubaDiving.SummaryFields

| **字段**列表 | 描述 | **类型** | 可选/必选 |
| --- | --- | --- | --- |
| scubaDivingFeature | 水肺潜水特征数据 | [ScubaDivingFeature](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#scubadivingfeature) | M |
| location | 位置统计 | [LocationSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#locationsummary) | O |
| divingDepth | 潜水深度统计 | [DivingDepthSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#divingdepthsummary) | O |
| waterTemperature | 水温统计 | [WaterTemperatureSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#watertemperaturesummary) | O |

#### 水肺潜水关联的明细数据说明

- 字段定义：exerciseSequenceHelper.scubaDiving.DetailFields

| **字段**列表 | 描述 | **类型** | 可选/必选 |
| --- | --- | --- | --- |
| divingDepth | 潜水深度详情 | [DivingDepth](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#divingdepth)[] | O |
| waterTemperature | 水温详情 | [WaterTemperature](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#watertemperature)[] | O |

---
title: "压力"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/health-wearable-stress
fileName: health-wearable-stress
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > Health Service Kit（运动健康服务） > 应用开发 > Wearable应用开发 > 开放数据类型 > 采样数据"
updated: "2026-11-30 07:09:29"
---
# 压力

此数据记录用户在某一刻的压力数据，每一条数据都代表该时刻的压力状态。

- Harmony SDK类型常量：samplePointHelper.stress.DATA_TYPE

#### OAuth权限

联盟卡片申请的权限名称：健康数据 > 压力数据

#### 采样明细数据

#### 明细字段说明

- 字段定义：samplePointHelper.stress.Fields

| **字段**列表 | 描述 | **类型** | 可选/必选 | 单位 | 取值范围 |
| --- | --- | --- | --- | --- | --- |
| stressScore | 压力得分 | number | M | - | [1, 99] |

#### 数据开放说明

| 开放API | 查询及时性 | 数据源 |
| --- | --- | --- |
| [healthStore.readData](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#healthstorereaddata) | 小时级 | 智能穿戴（智能表） |

#### 采样统计数据

**聚合统计策略说明**

- 字段定义：samplePointHelper.stress.AggregateFields

| **字段**列表 | 描述 | 聚合策略 | **类型** | 单位 |
| --- | --- | --- | --- | --- |
| stressScore | 压力得分 | avg \| max \| min \| last \| count | number | - |

#### 数据开放说明

| 开放API | 查询及时性 | 数据源 |
| --- | --- | --- |
| [healthStore.aggregateData](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#healthstoreaggregatedata) | 小时级 | 智能穿戴（智能表） |

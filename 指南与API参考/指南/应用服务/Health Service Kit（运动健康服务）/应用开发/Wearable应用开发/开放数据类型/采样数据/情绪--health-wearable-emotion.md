---
title: "情绪"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/health-wearable-emotion
fileName: health-wearable-emotion
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > Health Service Kit（运动健康服务） > 应用开发 > Wearable应用开发 > 开放数据类型 > 采样数据"
updated: "2026-11-30 07:09:29"
---
# 情绪

此数据记录用户在某时刻的情绪数据。

Harmony SDK类型常量：[samplePointHelper.emotion.DATA_TYPE](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-samplepointhelper#常量-4)

#### OAuth权限

联盟卡片申请的权限名称：健康数据 > 情绪数据

#### 采样明细数据

#### 明细字段说明

字段定义：[samplePointHelper.emotion.Fields](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-samplepointhelper#fields-4)

| **字段**列表 | 描述 | **类型** | 可选/必选 | 单位 | 取值范围 |
| --- | --- | --- | --- | --- | --- |
| emotionStatus | 情绪状态 | number | M | - | [0, 100) 当前运动健康App仅展示以下值： 1：不愉悦 2：平静 3：愉悦 |

#### 数据开放说明

| 开放API | 查询及时性 | 数据源 |
| --- | --- | --- |
| [healthStore.readData](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#healthstorereaddata) | 小时级 | 智能穿戴（智能表） |

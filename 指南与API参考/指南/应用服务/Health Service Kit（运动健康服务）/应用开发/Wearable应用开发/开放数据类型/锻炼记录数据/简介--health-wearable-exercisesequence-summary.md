---
title: "简介"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/health-wearable-exercisesequence-summary
fileName: health-wearable-exercisesequence-summary
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > Health Service Kit（运动健康服务） > 应用开发 > Wearable应用开发 > 开放数据类型 > 锻炼记录数据"
updated: "2026-11-30 07:09:29"
---
# 简介

用户一段持续时间的锻炼记录数据，由运动类型、应用信息、时间范围、关联的详情数据、关联的统计数据等组成，如户外跑步、户外骑行等锻炼记录。

开发者可以通过[锻炼记录数据查询](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#healthstorereaddata-1)接口获取华为运动健康App“运动记录”卡片中的数据。

锻炼记录数据模型组成参考[ExerciseSequence](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#exercisesequence)。

锻炼记录类型常量：[exerciseSequenceHelper.DATA_TYPE](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-exercisesequencehelper#常量)

#### OAuth权限

联盟卡片申请的权限名称：

锻炼记录 > 锻炼记录概要

锻炼记录 > 锻炼记录详情数据

锻炼记录 > 锻炼记录位置详情数据

- 如需读/写锻炼记录，请申请锻炼记录概要的读/写权限。
- 如需读/写锻炼记录且关联对应的详情数据，则需同时申请锻炼记录概要读/写权限、锻炼记录详情数据的读/写权限。
- 如需读/写锻炼记录且关联的详情数据包含位置详情，则需同时申请锻炼记录概要读/写权限、锻炼记录详情数据读/写、锻炼记录位置详情数据的读/写权限。

#### 数据开放说明

| 开放API | 查询及时性 | 数据源 |
| --- | --- | --- |
| [healthStore.readData](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#healthstorereaddata-1) | 分钟级 | 智能穿戴（智能表） |

---
title: "healthDataTypes (运动健康数据类型常量)(Lite)"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthdatatypes-lite
fileName: health-api-healthdatatypes-lite
lang: cn
section: "指南与API参考 > API参考 > 应用服务 > Health Service Kit（运动健康服务） > ArkTS API > 运动健康数据类型常量及模型定义"
updated: "2026-11-30 07:17:13"
---
# healthDataTypes (运动健康数据类型常量)(Lite)

本模块提供运动健康数据类型常量。

**起始版本：** 6.1.1(24)

#### 导入模块

```
import healthStore from '@hms.health.store';
```

此模块为healthStore子模块，需通过healthStore.healthDataTypes方式使用。

#### 常量

**系统能力：** SystemCapability.Health.HealthStore.Lite

**起始版本：** 6.1.1(24)

**模型约束：** 此接口仅可在FA模型下使用。

| 名称 | 类型 | 说明 |
| --- | --- | --- |
| WORKOUT | [healthStore.DataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore-lite#datatype) | 锻炼记录数据类型。 |
| WORKOUT_SUMMARY | [healthStore.DataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore-lite#datatype) | 锻炼记录统计数据类型。 |
| WORKOUT_DETAIL | [healthStore.DataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore-lite#datatype) | 锻炼记录详情数据类型。 |
| WORKOUT_REALTIME | [healthStore.DataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore-lite#datatype) | 锻炼实时数据类型。 |
| BADMINTON | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore-lite#subdatatype) | 羽毛球子数据类型。 |
| PICKLEBALL | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore-lite#subdatatype) | 匹克球子数据类型。 |
| SOCCER | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore-lite#subdatatype) | 足球子数据类型。 |
| STAIR_CLIMBING | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore-lite#subdatatype) | 爬楼子数据类型。 |
| STRENGTH_TRAINING | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore-lite#subdatatype) | 力量训练子数据类型。 |
| TENNIS | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore-lite#subdatatype) | 网球子数据类型。 |
| OUTDOOR_SNOWBOARD | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore-lite#subdatatype) | 户外单板滑雪子数据类型。 **起始版本：** 26.0.1 |
| INDOOR_SNOWBOARD | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore-lite#subdatatype) | 室内单板滑雪子数据类型。 **起始版本：** 26.0.1 |
| OUTDOOR_SKIING | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore-lite#subdatatype) | 户外双板滑雪子数据类型。 **起始版本：** 26.0.1 |
| INDOOR_SKIING | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore-lite#subdatatype) | 室内双板滑雪子数据类型。 **起始版本：** 26.0.1 |
| CROSS_COUNTRY_SKIING | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore-lite#subdatatype) | 越野滑雪子数据类型。 **起始版本：** 26.0.1 |
| SKI_MOUNTAINEERING | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore-lite#subdatatype) | 滑雪登山子数据类型。 **起始版本：** 26.0.1 |
| PADEL | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore-lite#subdatatype) | 笼式网球子数据类型。 **起始版本：** 26.0.1 |
| PILATES | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore-lite#subdatatype) | 普拉提子数据类型。 **起始版本：** 26.0.1 |
| RUNNING | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore-lite#subdatatype) | 户外跑步子数据类型。 **起始版本：** 26.0.1 |
| FREE_TRAINING | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore-lite#subdatatype) | 自由训练子数据类型。 **起始版本：** 26.0.1 |
| CYCLING | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore-lite#subdatatype) | 户外骑行子数据类型。 **起始版本：** 26.0.1 |

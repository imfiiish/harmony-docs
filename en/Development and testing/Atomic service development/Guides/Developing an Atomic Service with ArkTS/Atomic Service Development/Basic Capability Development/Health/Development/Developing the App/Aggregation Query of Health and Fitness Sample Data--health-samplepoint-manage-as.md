---
title: "Aggregation Query of Health and Fitness Sample Data"
source: https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/health-samplepoint-manage-as
fileName: health-samplepoint-manage-as
lang: en
section: "Development and testing > Atomic service development > Guides > Developing an Atomic Service with ArkTS > Atomic Service Development > Basic Capability Development > Health > Development > Developing the App"
updated: "2026-11-19 02:50:32"
---
# Aggregation Query of Health and Fitness Sample Data

#### Use Cases

Health sample data refers to specific types of data collected at a particular moment or over a period. Each sample consists of a timestamp, a measured value, and a data source, and supports aggregation queries.

#### API Description

| API | Description |
| --- | --- |
| [aggregateData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthstore#healthstoreaggregatedata)<T extends [AggregateResult](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthstore#aggregateresult)>(request: [AggregateRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthstore#aggregaterequest) \| [AggregateRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthstore#aggregaterequest)[]): Promise<T[]> | Performs an aggregation query on the health and fitness sample data. You can set the data types and aggregation metrics by calling [AggregateRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthstore#aggregaterequest). |

There is a delay in data reporting when you call **aggregateData** to read daily activity data. Therefore, you are advised to use the API for [reading real-time Activity rings data](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/health-three-ring-read-as) instead to read real-time daily activity data.

#### Before Getting Started

- Complete the operations described in [Applying for Health Service Kit](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/health-apply-as) and [Configuring the Client ID](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/health-configuration-client-id-as).
- Before calling an API for the first time, call the [init](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthstore#healthstoreinit) method to perform initialization.
- Make sure that you have obtained users' authorization for your app to access specific data types by calling the API for [requesting user authorization](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/health-add-permissions-as#requesting-user-authorization).
- For more information about error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-healthservice).

#### Development Procedure

#### Aggregation Query

1. Import the Health Service Kit functional module and related common modules.

```
import { healthStore } from '@kit.HealthServiceKit';
import { hilog } from '@kit.PerformanceAnalysisKit';
```

1. Create an aggregation query request.

```
let aggregateRequest: healthStore.AggregateRequest<healthStore.samplePointHelper.dailyActivities.AggregateFields> = {
  dataType: healthStore.samplePointHelper.dailyActivities.DATA_TYPE,
  metrics: {
    step: ['sum'],
    calorie: ['sum'],
    distance: ['sum'],
    climbHighAltitude:['sum'],
    isIntensity: ['sum'],
    isStand: ['sum']
 },
  groupBy: {
    unitType: healthStore.GroupUnitType.DAY
  },
  startLocalDate: '10/30/2023',
  endLocalDate: '10/30/2023'
}
```

1. Call aggregateData to query the data and process the returned result.

```
try {
  const aggregateResults = await healthStore.aggregateData<healthStore.samplePointHelper.dailyActivities.AggregateResult>(aggregateRequest);
  hilog.info(0x0000, 'testTag', 'Succeeded in reading data.');
  aggregateResults.forEach((aggregateResult) => {
    hilog.info(0x0000, 'testTag', `the start time is ${aggregateResult.startTime}.`);
    hilog.info(0x0000, 'testTag', `the end time is ${aggregateResult.endTime}.`);
    Object.keys(aggregateResult.fields).forEach((fieldName) => {
      hilog.info(0x0000, 'testTag', `the sum of ${fieldName} is ${aggregateResult.fields[fieldName].sum}.`);
    });
  });
} catch (err) {
  hilog.error(0x0000, 'testTag', `Failed to read data. Code: ${err.code}, message: ${err.message}`);
}
```

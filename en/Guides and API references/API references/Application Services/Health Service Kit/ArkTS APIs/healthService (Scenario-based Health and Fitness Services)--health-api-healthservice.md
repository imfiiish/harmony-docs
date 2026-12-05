---
title: "healthService (Scenario-based Health and Fitness Services)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthservice
fileName: health-api-healthservice
lang: en
section: "Guides and API references > API references > Application Services > Health Service Kit > ArkTS APIs"
updated: "2026-12-02 11:54:56"
---
# healthService (Scenario-based Health and Fitness Services)

This module provides scenario-based health and fitness services.

**Description**

For the system capability SystemCapability.Health.HealthService, use [canIUse()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-syscap#caniuse) to check whether the current device supports this system capability and the corresponding APIs.

**Since:** 5.0.0(12)

#### Modules to Import

```
import { healthService } from '@kit.HealthServiceKit';
```

#### SampleEvent

Linkage control event.

**System capability:** SystemCapability.Health.HealthService

**Since:** 5.1.0(18)

**Model restriction:** This API can be used only in the stage model.

| **Name** | **Type** | Read-Only | Optional | **Description** |
| --- | --- | --- | --- | --- |
| eventId | number | No | No | Event ID. |
| eventLevel | number | No | No | Event level. The value range is [0, 255]. |
| eventData | string | No | No | Information carried in an event. |
| srcPkgName | string | No | Yes | Package name of the event sender. If this parameter is not set, it is empty by default. |
| destPkgName | string | No | Yes | Package name of the event receiver. If this parameter is not set, it is empty by default. |

#### SampleReal

SampleReal<K extends Record<string, [healthStore.HealthValueType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthstore#healthvaluetype)> = Record<string, [healthStore.HealthValueType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthstore#healthvaluetype)>>

Linkage real-time workout data.

**System capability:** SystemCapability.Health.HealthService

**Since:** 5.1.0(18)

**Model restriction:** This API can be used only in the stage model.

| **Name** | **Type** | Read-Only | Optional | **Description** |
| --- | --- | --- | --- | --- |
| dataType | [healthStore.DataType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthstore#datatype) | No | No | Real-time fused data type. |
| time | number | No | No | Generation time of real-time fused data. The value is a Unix timestamp, in milliseconds. |
| fields | Pick<K, keyof K> | No | No | Real-time fused data field. |
| deviceUniqueId | string | No | Yes | Real-time fused data source. If this parameter is not set, it is empty by default. |

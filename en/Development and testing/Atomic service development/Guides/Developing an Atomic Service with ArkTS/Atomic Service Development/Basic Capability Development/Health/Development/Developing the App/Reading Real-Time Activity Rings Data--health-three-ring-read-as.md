---
title: "Reading Real-Time Activity Rings Data"
source: https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/health-three-ring-read-as
fileName: health-three-ring-read-as
lang: en
section: "Development and testing > Atomic service development > Guides > Developing an Atomic Service with ArkTS > Atomic Service Development > Basic Capability Development > Health > Development > Developing the App"
updated: "2026-11-19 02:50:33"
---
# Reading Real-Time Activity Rings Data

#### Use Cases

Real-time Activity rings data includes real-time step count, active calories, workout duration, hours active, and workout goals.

This API requires the permission to read daily activity data. For details, please refer to [Permission Description](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/health-permission-description-as).

#### API Description

| API | Description |
| --- | --- |
| [readActivityReport](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthservice#workoutreadactivityreport)(): Promise<[ActivityReport](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthservice#activityreport)> | Reads real-time Activity rings data. |

#### Before Getting Started

- Complete the operations described in [Applying for Health Service Kit](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/health-apply-as) and [Configuring the Client ID](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/health-configuration-client-id-as).
- Before calling an API for the first time, call the [init](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthstore#healthstoreinit) method to perform initialization.
- Make sure that you have obtained users' authorization for your app to read daily activity data by calling the API for [requesting user authorization](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/health-add-permissions-as#requesting-user-authorization) before your app can read real-time Activity rings data. For details, please refer to [Permission Description](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/health-permission-description-as).
- For more information about error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-healthservice).

#### Development Procedure

#### Reading Real-Time Activity Rings Data

1. Import the Health Service Kit functional module and related common modules.

```
import { healthService } from '@kit.HealthServiceKit';
import { hilog } from '@kit.PerformanceAnalysisKit';
```

1. Call readActivityReport to read real-time Activity rings data and process the returned result.

```
try {
  const result: healthService.workout.ActivityReport = await healthService.workout.readActivityReport();
  hilog.info(0x0000, 'testTag', 'Succeeded in reading ActivityReport');
  Object.keys(result).forEach(key => {
    hilog.info(0x0000, 'testTag', `the ${key} is ${result[key]}`);
  });
} catch (err) {
  hilog.error(0x0000, 'testTag', `Failed to read ActivityReport. Code: ${err.code}, message: ${err.message}`);
}
```

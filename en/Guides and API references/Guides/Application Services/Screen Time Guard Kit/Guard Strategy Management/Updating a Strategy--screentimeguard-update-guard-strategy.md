---
title: "Updating a Strategy"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/screentimeguard-update-guard-strategy
fileName: screentimeguard-update-guard-strategy
lang: en
section: "Guides and API references > Guides > Application Services > Screen Time Guard Kit > Guard Strategy Management"
updated: "2026-12-02 11:48:56"
---
# Updating a Strategy

#### Use Cases

When a screen time guard app needs to adjust an existing guard strategy, it can call the guard strategy update API. Screen Time Guard Kit can modify a specified strategy based on the strategy name and the new strategy configurations passed in the parameters, for example, adjusting the downtime of a managed app. Once the strategy is modified and saved, the system manages user screen usage based on the updated strategy.

#### Service Process

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b7/v3/yqQUKCcVR8GGYvPV-duZfQ/en-us_image_0000002828550537.png?HW-CC-KV=V1&HW-CC-Date=20261205T130505Z&HW-CC-Expire=31536000000&HW-CC-Sign=66DEEC323448068475D0DFF6AE6FD6FC3A91D563E03984700D4115C41367D8A8)

The process is as follows:

1. Your app calls the guard strategy update API. Then, Digital Balance is started to check whether your app has obtained the required permission and user authorization.
2. If the required permission or user authorization is not available, Digital Balance returns an error code. If the required permission and user authorization have been obtained, Digital Balance parses the input parameters to obtain the strategy name and checks whether the strategy exists and whether it is valid.
3. If the strategy exists and is valid, Digital Balance records it to the local database. Otherwise, Digital Balance returns an error code.

1. The name of the strategy to be updated must match an existing strategy name. Otherwise, an error indicating that the strategy does not exist will be reported.
2. A new strategy name can be the same as that of the strategy to be updated, but cannot duplicate any other existing strategy names. Otherwise, an error indicating a parameter error will be reported.

#### API Description

The following table describes the guard strategy update API.

| API | Description |
| --- | --- |
| [updateGuardStrategy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/screentimeguard-guardservice#updateguardstrategy)(strategyName: string, guardStrategy: [GuardStrategy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/screentimeguard-guardservice#guardstrategy)): Promise<void> | Updates a screen time guard strategy. |

#### Prerequisites

To update guard strategies, you need to request user authorization first. For details, please refer to [Requesting User Authorization](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/screentimeguard-request-user-auth).

#### Development Procedure

1. Import required modules.
  ```
  import { guardService } from '@kit.ScreenTimeGuardKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  ```
2. Call **updateGuardStrategy** to update a guard strategy.
  ```
  private async updateStrategy(strategyName: string, guardStrategy: guardService.GuardStrategy): Promise<void> {
    try {
      await guardService.updateGuardStrategy(strategyName, guardStrategy);
    } catch (error) {
      let err: BusinessError = error as BusinessError;
      hilog.error(0x0000, 'GuardService',
        `updateGuardStrategy failed, errCode is ${err.code}, errMessage is ${err.message}`);
    }
  }
  ```

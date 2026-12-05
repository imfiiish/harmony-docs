---
title: "Deleting a Strategy"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/screentimeguard-remove-guard-strategy
fileName: screentimeguard-remove-guard-strategy
lang: en
section: "Guides and API references > Guides > Application Services > Screen Time Guard Kit > Guard Strategy Management"
updated: "2026-12-02 11:49:19"
---
# Deleting a Strategy

#### Use Cases

When a screen time guard app wants to delete a screen time guard strategy, it can call the guard strategy deletion API. Digital Balance then deletes the strategy based on the strategy name passed to the API. Once the strategy is deleted, the user screen usage management based on this strategy is no longer performed.

#### Service Process

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/86/v3/qVkA7VyrQ52N7NVl8mLkoA/en-us_image_0000002800110648.png?HW-CC-KV=V1&HW-CC-Date=20261205T130506Z&HW-CC-Expire=31536000000&HW-CC-Sign=8AD8A266A20E0BF8F1A7B920742BB717539EE514CCD2D88459D71B820ED070BE)

The process is as follows:

1. Your app calls the guard strategy deletion API. Then, Digital Balance is started to check whether your app has obtained the required permission and user authorization.
2. If the required permission or user authorization is not available, Digital Balance returns an error code. If the required permission and user authorization have been obtained, Digital Balance parses the input parameters to obtain the strategy name and checks whether the strategy exists.
3. If the strategy does not exist, Digital Balance returns an error code. If the strategy exists, Digital Balance checks whether the strategy is in execution.
4. If the strategy is in execution, Digital Balance stops it first and then deletes it.

#### API Description

The following table describes the guard strategy deletion API.

| API | Description |
| --- | --- |
| [removeGuardStrategy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/screentimeguard-guardservice#removeguardstrategy)(strategyName: string): Promise<void> | Deletes a guard strategy. |

#### Prerequisites

To delete guard strategies, you need to request user authorization first. For details, please refer to [Requesting User Authorization](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/screentimeguard-request-user-auth).

#### Development Procedure

1. Import required modules.
  ```
  import { guardService } from '@kit.ScreenTimeGuardKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  ```
2. Call **removeGuardStrategy** to delete a guard strategy.
  ```
  private async removeStrategy(strategyName: string): Promise<void> {
    try {
      await guardService.removeGuardStrategy(strategyName);
    } catch (error) {
      let err: BusinessError = error as BusinessError;
      hilog.error(0x0000, 'GuardService',
        `removeGuardStrategy failed, errCode is ${err.code}, errMessage is ${err.message}`);
    }
  }
  ```

---
title: "Querying Strategy Execution Data"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/screentimeguard-query-guard-strategy-data
fileName: screentimeguard-query-guard-strategy-data
lang: en
section: "Guides and API references > Guides > Application Services > Screen Time Guard Kit > Guard Strategy Management"
updated: "2026-12-02 11:49:19"
---
# Querying Strategy Execution Data

#### Use Cases

Since version 26.0.0, Screen Time Guard Kit allows users to query the execution data of a screen time guard strategy, such as the usage duration.

#### Service Process

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/39/v3/oAKLDVEtSvu8FPzqimncrw/en-us_image_0000002800270582.png?HW-CC-KV=V1&HW-CC-Date=20261205T130506Z&HW-CC-Expire=31536000000&HW-CC-Sign=A8F61C3C162FD19636D4C82654D00DB4DFB04AA6E9D9BEBDA422AF36F3E47601)

The process is as follows:

1. Your app calls the API for querying guard strategy execution data. Then, Digital Balance is started to check whether your app has obtained the required permission and user authorization.
2. If the required permission or user authorization is not available, Digital Balance returns an error code. If the required permission and user authorization have been obtained, Digital Balance parses the input parameters to obtain the strategy name and checks whether the strategy exists.
3. If the strategy does not exist, Digital Balance returns an error code. If the strategy exists, Digital Balance checks whether the strategy type is [INCLUSIVE_DURATION_TYPE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/screentimeguard-guardservice#timestrategytype).
4. If the strategy type is not INCLUSIVE_DURATION_TYPE, Digital Balance returns an error code. If the strategy type is INCLUSIVE_DURATION_TYPE, Digital Balance checks whether the strategy is in execution.
5. If the strategy is not being executed, Digital Balance returns an error code. If the strategy is being executed, Digital Balance queries and returns the app usage duration under the strategy.

#### API Description

The following table lists the key API for querying strategy execution data.

| API | Description |
| --- | --- |
| [queryGuardStrategyData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/screentimeguard-guardservice#queryguardstrategydata)(strategyName: string): Promise<[GuardStrategyData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/screentimeguard-guardservice#guardstrategydata)> | Queries the execution data of a guard strategy. |

Currently, only the execution data of [INCLUSIVE_DURATION_TYPE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/screentimeguard-guardservice#timestrategytype) guard strategies can be queried.

#### Prerequisites

To query guard strategy execution data, you need to request user authorization. For details, please refer to [Requesting User Authorization](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/screentimeguard-request-user-auth).

#### Development Procedure

1. Import required modules.
  ```
  import { guardService } from '@kit.ScreenTimeGuardKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  ```
2. Call the **queryGuardStrategyData** API to query the execution data of the corresponding screen time guard strategy.
  ```
  private async getStrategyData(strategyName: string): Promise<guardService.GuardStrategyData> {
    let usageData: guardService.GuardStrategyData = { usageDuration: 0 };
    try {
      // Query the used duration of the strategies of the INCLUSIVE_DURATION_TYPE type.
      usageData = await guardService.queryGuardStrategyData(strategyName);
    } catch (error) {
      let err: BusinessError = error as BusinessError;
      hilog.error(0x0000, 'GuardService',
        `queryGuardStrategyData failed, errCode is ${err.code}, errMessage is ${err.message}`);
    }
    return usageData;
  }
  ```

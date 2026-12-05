---
title: "Queries Strategy Configuration Data"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/screentimeguard-query-guard-strategies
fileName: screentimeguard-query-guard-strategies
lang: en
section: "Guides and API references > Guides > Application Services > Screen Time Guard Kit > Guard Strategy Management"
updated: "2026-12-02 11:49:11"
---
# Queries Strategy Configuration Data

#### Use Cases

When a screen time guard app intends to view all added guard strategies, it can call the guard strategy query API. Upon a successful call, the app can retrieve the configuration data of all added guard strategies, such as the downtime or allowed usage time of managed apps.

#### Service Process

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8b/v3/pC8Q0eqTTN-YnprrV-P7Vw/en-us_image_0000002828670469.png?HW-CC-KV=V1&HW-CC-Date=20261205T130506Z&HW-CC-Expire=31536000000&HW-CC-Sign=68053F3882428E25EF4FECD83067604A8FD0E42C10504D9F1F2E295228F6E520)

The process is as follows:

1. Your app calls the guard strategy query API. Then, Digital Balance is started to check whether your app has obtained the required permission and user authorization.
2. If the required permission or user authorization is not available, Digital Balance returns an error code. If the required permission and user authorization have been obtained, all guard strategies for the app are returned.

#### API Description

The following table describes the guard strategy query API.

| API | Description |
| --- | --- |
| [queryGuardStrategies](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/screentimeguard-guardservice#queryguardstrategies)(): Promise<[GuardStrategy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/screentimeguard-guardservice#guardstrategy)[]> | Queries all guard strategies for an app. |

#### Prerequisites

To query guard strategies, you need to request user authorization first. For details, please refer to [Requesting User Authorization](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/screentimeguard-request-user-auth).

#### Development Procedure

1. Import required modules.
  ```
  import { guardService } from '@kit.ScreenTimeGuardKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  ```
2. Call **queryGuardStrategies** to query all guard strategies for your app.
  ```
  private async isStrategyExist(strategyName: string): Promise<boolean> {
    try {
      let guardStrategies: guardService.GuardStrategy[] = await guardService.queryGuardStrategies();
      for (let i = 0; i < guardStrategies.length; i++) {
        if (guardStrategies[i].name === strategyName) {
          return true;
        }
      }
    } catch (error) {
      let err: BusinessError = error as BusinessError;
      hilog.error(0x0000, 'GuardService',
        `queryGuardStrategies failed, errCode is ${err.code}, errMessage is ${err.message}`);
    }
    return false;
  }
  ```

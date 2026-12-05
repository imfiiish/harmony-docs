---
title: "Adding a Strategy"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/screentimeguard-add-guard-strategy
fileName: screentimeguard-add-guard-strategy
lang: en
section: "Guides and API references > Guides > Application Services > Screen Time Guard Kit > Guard Strategy Management"
updated: "2026-12-02 11:48:48"
---
# Adding a Strategy

#### Use Cases

When a screen time guard app wants to add a screen time guard strategy, it can call the API for adding a guard strategy. The downtime for specified apps will be set based on the strategy configurations passed in the parameters. Once the strategy is created and started, the system will perform user screen usage management based on this strategy.

#### Service Process

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c3/v3/QkG7iTfhRpWgJ34RlcuBDw/en-us_image_0000002800110644.png?HW-CC-KV=V1&HW-CC-Date=20261205T130505Z&HW-CC-Expire=31536000000&HW-CC-Sign=2D1154E00B09A19CCE8FB7854519D8EFC50E6703175E0073B646AAD1EF518ADE)

The process is as follows:

1. Your app calls the guard strategy creation API. Then, Digital Balance is started to check whether your app has obtained the required permission and user authorization.
2. If the required permission or user authorization is not available, Digital Balance returns an error code. If the required permission and user authorization have been obtained, Digital Balance parses the input parameters to obtain the strategy and checks whether the strategy is valid, whether it is duplicate, and whether the total number of strategies exceeds the upper limit.
3. If the strategy is valid and not duplicate and the total number of strategies is within the upper limit, Digital Balance records it to the local database. Otherwise, Digital Balance returns an error code.

1. You can set the time strategy type via [TimeStrategyType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/screentimeguard-guardservice#timestrategytype). The start and end time strategy takes effect between the specified start time and end time each day. The total duration strategy takes effect for a specified total duration on a day. The shared duration strategy indicates that all apps associated with the strategy share the same duration quota.
2. You can set the restriction type via [RestrictionType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/screentimeguard-guardservice#restrictiontype). When the restriction type is trustlist, apps that are not in the trustlist are managed. When the restriction type is blocklist, apps in the blocklist are managed.
3. You can set the weekly strategy execution days via [TimeStrategy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/screentimeguard-guardservice#timestrategy). A numeric array with values ranging from 1 to 7 can be specified, indicating the execution days from Monday to Sunday. If this parameter is not set, the strategy is executed only once.

#### API Description

The following table describes the API for adding a guard strategy.

| API | Description |
| --- | --- |
| [addGuardStrategy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/screentimeguard-guardservice#addguardstrategy)(guardStrategy: [GuardStrategy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/screentimeguard-guardservice#guardstrategy)): Promise<void> | Adds a screen time guard strategy. |

#### Prerequisites

To add a guard strategy, you need to request user authorization first. For details, please refer to [Requesting User Authorization](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/screentimeguard-request-user-auth).

#### Development Procedure

1. Import required modules.
  ```
  import { guardService } from '@kit.ScreenTimeGuardKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  ```
2. Define a screen time guard strategy.
  ```
  private guardStrategy: guardService.GuardStrategy = {
    name: 'GuardStrategy', // Strategy name, which is defined by you.
    timeStrategy: {
      type: guardService.TimeStrategyType.START_END_TIME_TYPE, // Specify the time strategy type. In this example, the start and end time strategy is used.
      startTime: '19:00', // Start time of the screen time guard period. In this example, it starts at 19:00.
      endTime: '21:00', // End time of the screen time guard period. In this example, it ends at 21:00.
      repeat: [1, 2, 3, 4, 5, 6, 7] // Recurring days. In this example, the strategy takes effect from Monday to Sunday.
    },
    appInfo: { appTokens: [] }, // App tokens. You can call the startAppPicker API to obtain the tokens.
    appRestrictionType: guardService.RestrictionType.BLOCKLIST_TYPE // Restriction type. In this example, the blocklist type is used, indicating that the apps specified by appInfo are restricted.
  };
  ```
3. Call **addGuardStrategy** to add a screen time guard strategy.
  ```
  private async addStrategy(guardStrategy: guardService.GuardStrategy): Promise<void> {
    try {
      await guardService.addGuardStrategy(guardStrategy);
    } catch (error) {
      let err: BusinessError = error as BusinessError;
      hilog.error(0x0000, 'GuardService',
        `addGuardStrategy failed, errCode is ${err.code}, errMessage is ${err.message}`);
    }
  }
  ```

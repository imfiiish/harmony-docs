---
title: "Starting a Strategy"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/screentimeguard-start-guard-strategy
fileName: screentimeguard-start-guard-strategy
lang: en
section: "Guides and API references > Guides > Application Services > Screen Time Guard Kit > Guard Strategy Management"
updated: "2026-12-02 11:49:14"
---
# Starting a Strategy

#### Use Cases

Guard strategies must be started to take effect. Once a guard strategy is started, the system will perform user screen usage management based on this strategy. Currently, guard strategies can be started immediately or at a specified time in the future.

Since version 26.0.0, guard strategies can be started at a specified time.

#### User Experience Design

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/42/v3/sC09RYs9RYevHqiBr-5AfA/en-us_image_0000002800270580.png?HW-CC-KV=V1&HW-CC-Date=20261205T130506Z&HW-CC-Expire=31536000000&HW-CC-Sign=1969AB6B9B6E69B1625D9A64E382C1AA376843F92A29FBE57EC811B7EB2E0151)

#### Service Process

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a7/v3/ZVMfdXgyRAqRjN7z65KoEw/en-us_image_0000002800110646.png?HW-CC-KV=V1&HW-CC-Date=20261205T130506Z&HW-CC-Expire=31536000000&HW-CC-Sign=7031AE9E2AB871BDC8AF3E6199C696C6FBF60FA6A3739E51E4A58451339EA245)

The process is as follows:

1. (Optional) Your app inherits from **TimeGuardExtensionAbility** to implement the **onStart** method.
2. Your app calls the guard strategy start API. Then, Digital Balance is started to check whether your app has obtained the required permission and user authorization.
3. If the required permission or user authorization is not available, Digital Balance returns an error code. If the required permission and user authorization have been obtained, Digital Balance parses the input parameters to obtain the strategy name and checks whether the strategy exists.
4. If the strategy does not exist, Digital Balance returns an error code. If the strategy exists, Digital Balance checks whether the strategy is in execution.
5. If yes, Digital Balance returns an error code. If no, Digital Balance checks whether the start time is included in the request parameters.
6. If yes, the strategy will be started at the specified start time. If no, the strategy will be started immediately, and the startup status will be recorded.
7. After the strategy is started, system time modification will be disabled. If your app does not set any app configuration or is configured as non-uninstallable when [requesting user authorization](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/screentimeguard-request-user-auth#api-description), your app will be restricted from being uninstalled.
8. The strategy takes effect at its scheduled activation time. The **extension** process is started to execute the **onStart** callback of **TimeGuardExtensionAbility**.

#### API Description

The following table describes the guard strategy start API.

| API | Description |
| --- | --- |
| [startGuardStrategy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/screentimeguard-guardservice#startguardstrategy)(strategyName: string): Promise<void> | Starts a guard strategy by name. |
| [startGuardStrategy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/screentimeguard-guardservice#startguardstrategy-1)(strategyName: string, startDate: Date): Promise<void> | Starts a guard strategy at the specified time based on its name. |
| [onStart](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/screentimeguard-timeguardextensionability#onstart)(strategyName: string): Promise<void> | Executes specific logic when a guard strategy starts. |

1. The startGuardStrategy API allows your app to specify the time when a guard strategy starts. If the specified time is earlier than or equal to the current time, the strategy takes effect immediately. If the specified time is later than the current time, the strategy takes effect when the specified time arrives.
2. Screen Time Guard Kit starts a guard strategy at the minute-level time specified by startDate.

#### Prerequisites

To start a guard strategy, you need to request user authorization first. For details, please refer to [Requesting User Authorization](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/screentimeguard-request-user-auth).

#### Starting a Guard Strategy

1. Import required modules.
  ```
  import { guardService } from '@kit.ScreenTimeGuardKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  ```
2. Call **startGuardStrategy** to start a guard strategy.
  ```
  private async startStrategy(strategyName: string): Promise<void> {
    try {
      // Since version 6.0.0(20), this API can be called to start a guard strategy immediately.
      await guardService.startGuardStrategy(strategyName);
      // ...
    } catch (error) {
      let err: BusinessError = error as BusinessError;
      hilog.error(0x0000, 'GuardService',
        `startGuardStrategy failed, errCode is ${err.code}, errMessage is ${err.message}`);
    }
  }
  
  private async startStrategyAtSpecificTime(strategyName: string): Promise<void> {
    try {
      // Since version 26.0.0, this API can be called to start a guard strategy at a specified time.
      const now = new Date();
      const startDate = new Date(now.getTime() + 5 * 60 * 1000);
      await guardService.startGuardStrategy(strategyName, startDate);
      // ...
    } catch (error) {
      let err: BusinessError = error as BusinessError;
      hilog.error(0x0000, 'GuardService',
        `startGuardStrategy failed, errCode is ${err.code}, errMessage is ${err.message}`);
    }
  }
  ```

#### (Optional) Receiving the Strategy Activation Callback

If you need to execute specific logic (for example, sending a notification to a user) when a strategy takes effect, you can implement this by receiving the strategy activation callback.

1. Import required modules.
  ```
  import { TimeGuardExtensionAbility } from '@kit.ScreenTimeGuardKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  ```
2. Inherit from **TimeGuardExtensionAbility** and override the **onStart** callback.
  ```
  export default class TimeGuardExtAbility extends TimeGuardExtensionAbility {
    async onStart(strategyName: string): Promise<void> {
      hilog.info(0x0000, 'TimeGuardExtensionAbility', `Strategy-${strategyName} onStart`);
    }
  
    // ...
  }
  ```
3. Add the following code about the **extensionAbilities** node in the **module.json5** file of the **entry** module in your project:
  ```
  "extensionAbilities": [
    {
      "name": "TimeGuardExtAbility",
      "type": "screenTimeGuard",
      "srcEntry": "./ets/timeguardextability/TimeGuardExtAbility.ets",
      "exported": false,
      "skills": [
        {
          "actions": [
            "action.ohos.timeGuard.listener"
          ]
        }
      ],
    }
  ],
  ```

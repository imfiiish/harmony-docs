---
title: "Stopping a Strategy"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/screentimeguard-stop-guard-strategy
fileName: screentimeguard-stop-guard-strategy
lang: en
section: "Guides and API references > Guides > Application Services > Screen Time Guard Kit > Guard Strategy Management"
updated: "2026-12-02 11:49:16"
---
# Stopping a Strategy

#### Use Cases

When a screen time guard app wants to stop a guard strategy, it can call the guard strategy stop API with the strategy name passed. The screen time guard app then stops the strategy. Once the strategy is stopped, the user screen usage management based on this strategy is no longer performed.

#### User Experience Design

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/91/v3/9EF0NCF_RCOljV85QaaWwg/en-us_image_0000002828550539.png?HW-CC-KV=V1&HW-CC-Date=20261205T130506Z&HW-CC-Expire=31536000000&HW-CC-Sign=BD35339A2DB6E90ADB340DD94A23DFFDC11B31BDD92C633F4E6AAB9D9E57DEE0)

#### Service Process

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8f/v3/Tmxyr6NsTryy_aELpPtfDw/en-us_image_0000002828670471.png?HW-CC-KV=V1&HW-CC-Date=20261205T130506Z&HW-CC-Expire=31536000000&HW-CC-Sign=862CBE37D60E879C64CF099FEB808AE2B4A09C5830C8FC04F69B0CFAC3D9D89F)

The process is as follows:

1. (Optional) Your app inherits from **TimeGuardExtensionAbility** to implement the **onStop** method.
2. Your app calls the guard strategy stop API. Then, Digital Balance is started to check whether your app has obtained the required permission and user authorization.
3. If the required permission or user authorization is not available, Digital Balance returns an error code. If the required permission and user authorization have been obtained, Digital Balance parses the input parameters to obtain the strategy name and checks whether the strategy exists.
4. If the strategy does not exist, Digital Balance returns an error code. If the strategy exists, Digital Balance checks whether the strategy is in execution.
5. If the strategy is in execution, Digital Balance stops it and the strategy is properly stopped. Then, Digital Balance records its stopped status. If the strategy is not in execution, Digital Balance returns an error code indicating that the strategy is not currently executing.
6. If a strategy is stopped during its effective period, the **extension** process is started to execute the **onStop** callback of **TimeGuardExtensionAbility**. If a strategy is stopped when it is not effective, the **onStop** callback is not executed.
7. After the strategy is stopped, if the app has no started strategies, the app can be uninstalled.
8. After the strategy is stopped, if the device has no started strategies, the system time can be changed.

#### API Description

The following table describes the guard strategy stop API.

| API | Description |
| --- | --- |
| [stopGuardStrategy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/screentimeguard-guardservice#stopguardstrategy)(strategyName: string): Promise<void> | Stops a guard strategy by name. |
| [onStop](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/screentimeguard-timeguardextensionability#onstop)(strategyName: string): Promise<void> | Executes specific logic when a guard strategy stops. |

#### Prerequisites

To stop a guard strategy, you need to request user authorization first. For details, please refer to [Requesting User Authorization](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/screentimeguard-request-user-auth).

#### Stopping a Guard Strategy

1. Import required modules.
  ```
  import { guardService } from '@kit.ScreenTimeGuardKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  ```
2. Call **stopGuardStrategy** to stop a guard strategy.
  ```
  private async stopStrategy(strategyName: string): Promise<void> {
    try {
      await guardService.stopGuardStrategy(strategyName);
      // ...
    } catch (error) {
      let err: BusinessError = error as BusinessError;
      hilog.error(0x0000, 'GuardService',
        `stopGuardStrategy failed, errCode is ${err.code}, errMessage is ${err.message}`);
    }
  }
  ```

#### (Optional) Receiving the Strategy Invalidation Callback

If you need to execute specific logic (for example, sending a notification to a user) when a strategy becomes invalid, you can implement this by receiving the strategy invalidation callback.

1. Import required modules.
  ```
  import { TimeGuardExtensionAbility } from '@kit.ScreenTimeGuardKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  ```
2. Inherit from **TimeGuardExtensionAbility** and override the **onStop** callback.
  ```
  export default class TimeGuardExtAbility extends TimeGuardExtensionAbility {
    // ...
  
    async onStop(strategyName: string): Promise<void> {
      hilog.info(0x0000, 'TimeGuardExtensionAbility', `Strategy-${strategyName} onStop`);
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

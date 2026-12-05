---
title: "Triggering Callbacks When the App Authorization Switch Is Toggled On or Off on the Authorization List Page of Digital Balance"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/screentimeguard-switch-state-change-callback
fileName: screentimeguard-switch-state-change-callback
lang: en
section: "Guides and API references > Guides > Application Services > Screen Time Guard Kit > User Authorization Management"
updated: "2026-12-02 11:49:11"
---
# Triggering Callbacks When the App Authorization Switch Is Toggled On or Off on the Authorization List Page of Digital Balance

#### Use Cases

When a user turns on or off the authorization switch for an app on the authorization list page of Digital Balance, the system executes the callback method in [TimeGuardExtensionAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/screentimeguard-timeguardextensionability), allowing the screen time guard app to perceive changes in the user's authorization status.

1. The authorization list page of Digital Balance (access path: **Settings** > **Digital Balance** > ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/84/v3/NRPAXm8hS0WlSMiMkoBAjA/en-us_image_0000002828550533.png?HW-CC-KV=V1&HW-CC-Date=20261205T130505Z&HW-CC-Expire=31536000000&HW-CC-Sign=2DDB531D0C290B01F96CC28BFCC487A16C1A17B29DB0D6EB3048EEDBEEDC76A5) at the upper right corner > Apps with access to Digital Balance) is used to manage user authorizations for all screen time guard apps in a unified manner.
2. If a Digital Balance password has been set, the password needs to be entered to revoke app authorization on this page.
3. The **onUserAuthSwitchOn** or **onUserAuthSwitchOff** callback will not be triggered when your app calls the Screen Time Guard Kit API for requesting or revoking user authorization. They are triggered only when the app authorization switch is toggled on or off on the authorization list page of Digital Balance.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/83/v3/tfDDxHYfR-2TEAwpRxpmhg/en-us_image_0000002828670465.png?HW-CC-KV=V1&HW-CC-Date=20261205T130505Z&HW-CC-Expire=31536000000&HW-CC-Sign=5D72D8246EA82FA83B630BB5A4C0A843106F491EED7BFE48A84EDCE36B58C72C)

#### Service Process

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4d/v3/eS264ysaQxeUWk87nbRPuA/en-us_image_0000002800270576.png?HW-CC-KV=V1&HW-CC-Date=20261205T130505Z&HW-CC-Expire=31536000000&HW-CC-Sign=CC3BA6504DE5C5DEB5AC03B777D1B8D5823758895AF5003BACC41F95DA47AA56)

The process is as follows (using toggling off the user authorization switch as an example):

1. Your app inherits from **TimeGuardExtensionAbility** and implements the **onUserAuthSwitchOn** and **onUserAuthSwitchOff** methods to listen to the user authorization status.
2. When a user toggles off the user authorization switch on the authorization list page of Digital Balance, the **extension** process is started to execute the **onUserAuthSwitchOff** callback in **TimeGuardExtensionAbility**.
3. The app can execute specific logic in the **onUserAuthSwitchOff** callback.

#### API Description

The following table describes the key callback APIs triggered when the authorization switch is toggled on or off.

| API | Description |
| --- | --- |
| [onUserAuthSwitchOn](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/screentimeguard-timeguardextensionability#onuserauthswitchon)(): Promise<void> | Executes specific logic when a user grants authorization. |
| [onUserAuthSwitchOff](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/screentimeguard-timeguardextensionability#onuserauthswitchoff)(): Promise<void> | Executes specific logic when a user revokes authorization. |

1. **TimeGuardExtensionAbility** and the app run in different processes but share the same sandbox.
2. Direct data transfer is not supported between **TimeGuardExtensionAbility** and apps. To exchange data, use data persistence methods such as [User Preferences](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-data-preferences) and [RDB Store](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-data-relationalstore), or use the [CommonEventManager module](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-commoneventmanager).

#### Development Procedure

1. Import required modules.
  ```
  import { TimeGuardExtensionAbility } from '@kit.ScreenTimeGuardKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  ```
2. Inherit from **TimeGuardExtensionAbility** and override the **onUserAuthSwitchOn** and **onUserAuthSwitchOff** callbacks.
  ```
  export default class TimeGuardExtAbility extends TimeGuardExtensionAbility {
    // ...
    
    async onUserAuthSwitchOn(): Promise<void> {
      hilog.info(0x0000, 'TimeGuardExtensionAbility', 'onUserAuthSwitchOn');
    }
  
    async onUserAuthSwitchOff(): Promise<void> {
      hilog.info(0x0000, 'TimeGuardExtensionAbility', 'onUserAuthSwitchOff');
    }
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

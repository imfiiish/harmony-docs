---
title: "Redirecting from the Intercept Page to the Screen Time Guard App"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/screentimeguard-app-redirection
fileName: screentimeguard-app-redirection
lang: en
section: "Guides and API references > Guides > Application Services > Screen Time Guard Kit"
updated: "2026-12-02 11:48:22"
---
# Redirecting from the Intercept Page to the Screen Time Guard App

#### Use Cases

Screen Time Guard Kit allows users to redirect from the intercept page of a managed app to the screen time guard app to adjust current guard strategies. Since version 26.0.0, Screen Time Guard Kit allows the **want** parameter to carry information about the current guard strategy during redirection.

#### User Experience Design

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/54/v3/MUZm-NOUS3msm5x0Zix4Fg/en-us_image_0000002828550539.png?HW-CC-KV=V1&HW-CC-Date=20261205T130506Z&HW-CC-Expire=31536000000&HW-CC-Sign=04D6E7E05964F68B10CF281FACF55B1365C1E0DDABE226DD545BEF90A90AE6F6)

#### Service Process

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/05/v3/iUp4RIUeToWCSKFaXfCw_Q/en-us_image_0000002800110650.png?HW-CC-KV=V1&HW-CC-Date=20261205T130506Z&HW-CC-Expire=31536000000&HW-CC-Sign=3ABA9AF90A610B570B139897EC2DD04C1A0D63ECBF2DACCC3FD5C3FAD4357327)

The process is as follows:

1. When a managed app is unavailable due to an active guard strategy, a user taps the app. Digital Balance then displays the intercept page.
2. The user taps the redirect button at the bottom of the intercept page. Digital Balance queries the token of the managed app and the corresponding active guard strategies, and writes the strategy information to the custom parameters of **want**.
3. Digital Balance calls the [startAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext#startability) API to start the screen time guard app, with the passed **want** parameter carrying information about the current guard strategies.
4. Your app receives and parses the **want** parameter in the [onCreate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiability#oncreate) and [onNewWant](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiability#onnewwant) callbacks of the entry ability to obtain information such as the tokens of the managed apps and names of active guard strategies.

#### Parameter Description

The following table describes the custom parameters in **want**.

| Parameter | Type | Description |
| --- | --- | --- |
| token | string | Token of the managed app. |
| strategyNames | string[] | Name of the active guard strategy for the managed app. If there are multiple guard strategies, an array of these strategy names is returned. |
| isSetAppsRestriction | boolean | Indicates whether an active strategy contains [app access restrictions](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/screentimeguard-set-apps-restriction). **true**: yes. However, the names of these restrictions are not included in the **strategyNames** parameter. **false**: no |

#### Prerequisites

User authorization is required for the intercept page to navigate to the screen time guard app and pass guard strategy information. Refer to [Requesting User Authorization](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/screentimeguard-request-user-auth) to complete the authorization process first.

#### Redirecting from the Intercept Page to the Screen Time Guard App and Carrying Guard Strategy Information

1. Import required modules.
  ```
  import { UIAbility, Want } from '@kit.AbilityKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  ```
2. Receive and parse the **want** parameter in **onCreate** and **onNewWant** to obtain the current guard strategy information.
  ```
  export default class EntryAbility extends UIAbility {
  
    // This callback is triggered when an UIAbility instance is created.
    onCreate(want: Want): void {
      hilog.info(0x0000, 'GuardService', 'onCreate');
      let token: string = want.parameters?.['token'] as string;
      if (token !== undefined) {
        hilog.info(0x0000, 'GuardService', `Token: ${token}`);
      }
      let strategyNames: string[] = want.parameters?.['strategyNames'] as string[];
      if (strategyNames !== undefined) {
        hilog.info(0x0000, 'GuardService', `StrategyNames: ${strategyNames}`);
      }
      let isSetAppsRestriction: boolean = want.parameters?.['isSetAppsRestriction'] as boolean;
      if (isSetAppsRestriction !== undefined) {
        hilog.info(0x0000, 'GuardService', `IsSetAppsRestriction: ${isSetAppsRestriction}`);
      }
    }
  
    // ...
  
    // This callback is triggered when a started UIAbility instance is brought up again.
    onNewWant(want: Want): void {
      hilog.info(0x0000, 'GuardService', 'onNewWant');
      let token: string = want.parameters?.['token'] as string;
      if (token !== undefined) {
        hilog.info(0x0000, 'GuardService', `Token: ${token}`);
      }
      let strategyNames: string[] = want.parameters?.['strategyNames'] as string[];
      if (strategyNames !== undefined) {
        hilog.info(0x0000, 'GuardService', `StrategyNames: ${strategyNames}`);
      }
      let isSetAppsRestriction: boolean = want.parameters?.['isSetAppsRestriction'] as boolean;
      if (isSetAppsRestriction !== undefined) {
        hilog.info(0x0000, 'GuardService', `IsSetAppsRestriction: ${isSetAppsRestriction}`);
      }
    }
  
    // ...
  }
  ```

---
title: "Integration Solution"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/intents-local-rec-access-programme
fileName: intents-local-rec-access-programme
lang: en
section: "Guides and API references > Guides > AI > Intents Kit > Location-based Recommendation Solution"
updated: "2026-12-02 11:46:42"
---
# Integration Solution

#### Solution Overview

The location-based recommendation capability enables you your app or atomic service to share location data and related recommendation content via the cloud. Together with real-time locations, device statuses, and behavioral tags, the system makes smart decisions to deliver content through Celia Suggestions, better meeting user needs.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/86/v3/y8gcPg1PQ72TKr7nkzj1ng/en-us_image_0000002800110748.png?HW-CC-KV=V1&HW-CC-Date=20261205T130509Z&HW-CC-Expire=31536000000&HW-CC-Sign=23FD5102E9CFE074E3AABC98EBF2A475804348120520FE80945BA9519000536C)

#### Requesting the Proximity-based Service Permission

The proximity-based service is a core capability in Huawei's hardware-software synergy solution. It enables merchants to reach more HarmonyOS users and deliver highly targeted, high-quality services.

#### Intent Declaration

Take the travel tips search feature as an example. You need to register the **ViewTravelGuides** intent first.

Edit the **insight_intent.json** file to declare the intent. The **insight_intent.json** file must be placed in the **src/main/resources/base/profile/insight_intent.json** directory of any module. Only one **insight_intent.json** file can exist in the entire project.

```
{
  // List of intents supported by your app.
  // Declare the mandatory intents contained in the plugin supported by your app. Your declaration will be verified during app release.
  "insightIntents": [
    {
      // Intent name.
      // The name must comply with the Intents Kit specifications. Currently, only preconfigured intents for specific vertical domains are supported, while custom intents are not allowed.
      // Each intent name must be unique in an app.
      "intentName": "ViewTravelGuides",
      // Vertical domain to which the intent belongs.
      "domain": "TravelDomain",
      // Intent version number.
      // When a plugin references an intent, the intent version number will be verified. The intent can be called only when the version number is the same as that defined by the plugin.
      "intentVersion": "1.0.1",
      // Entry to the intent call logic.
      "srcEntry": "./ets/entryability/InsightIntentExecutorImpl.ets",
      "uiAbility": {
        // Ability that the intent belongs to.
        "ability": "EntryAbility",
        // UIAbility supports two execution modes: foreground and background.
        "executeMode": [
          "background",
          "foreground"
        ]
      }
    }
  ]
}
```

#### Device-Side Foreground Intent Call

Implement **InsightIntentExecutor** yourself, and in the corresponding callback, implement the capability to open the landing page (for example, the travel tips page displayed after a user taps a recommendation widget).

The procedure is as follows:

1. Extend **InsightIntentExecutor**.
2. Override the corresponding method. For example, to open a foreground page, override the **onExecuteInUIAbilityForegroundMode** method.
3. Identify the intent via its name (for example, **ViewTravelGuides**), pass the intent parameters (**param**) to the corresponding method, and open the corresponding landing page (for example, the travel tips page displayed after a user taps a recommendation widget).

```
import { insightIntent, InsightIntentExecutor } from '@kit.AbilityKit';
import { window } from '@kit.ArkUI';
import { BusinessError } from '@kit.BasicServicesKit';
/**
 * Intent call example. */
export default class InsightIntentExecutorImpl extends InsightIntentExecutor {
  private static readonly VIEW_TRAVEL_GUIDES = 'ViewTravelGuides';
  /**
   * Override the method to execute the intent in the foreground UIAbility.
   *
   * @param name Intent name.
   * @param param Intent parameters.
   * @param pageLoader Window.
   * @returns Intent call result.
   */
  onExecuteInUIAbilityForegroundMode(name: string, param: Record<string, Object>, pageLoader: window.WindowStage):
    Promise<insightIntent.ExecuteResult> {
    // Dispatch processing logic based on the intent name. You can implement page redirection as needed.
    switch (name) {
      case InsightIntentExecutorImpl.VIEW_TRAVEL_GUIDES:
        return this.viewTravelGuides(param, pageLoader);
      default:
        break;
    }
    return Promise.resolve({
      code: -1,
      result: {
        message: 'unknown intent'
      }
    } as insightIntent.ExecuteResult)
  }
  /**
   * Implement the function of viewing travel tips.
   *
   * @param param Intent parameters.
   * @param pageLoader Window.
   */
  private viewTravelGuides(param: Record<string, Object>, pageLoader: window.WindowStage): Promise<insightIntent.ExecuteResult> {
    return new Promise((resolve, reject) => {
      // TODO Implement an intent call. The input parameter of loadContent is the path to the landing page for viewing travel tips, for example, pages/TravelGuidePage.
      pageLoader.loadContent('pages/TravelGuidePage')
        .then(() => {
          let entityId: string = (param.items as Array<object>)?.[0]?.['entityId'];
          // TODO If the intent is successfully called, log content will be displayed here.
          resolve({
            code: 0,
            result: {
              message: 'Intent execute succeed'
            }
          });
        })
        .catch((err: BusinessError) => {
          // TODO Handle the failure if the intent fails to be called.
          resolve({
            code: -1,
            result: {
              message: 'Intent execute failed'
            }
          })
        });
    })
  }
}
```

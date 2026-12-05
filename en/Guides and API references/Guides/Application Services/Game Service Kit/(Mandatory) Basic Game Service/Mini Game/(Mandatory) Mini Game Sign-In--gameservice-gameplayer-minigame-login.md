---
title: "(Mandatory) Mini Game Sign-In"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/gameservice-gameplayer-minigame-login
fileName: gameservice-gameplayer-minigame-login
lang: en
section: "Guides and API references > Guides > Application Services > Game Service Kit > (Mandatory) Basic Game Service > Mini Game"
updated: "2026-12-02 11:49:35"
---
# (Mandatory) Mini Game Sign-In

After integrating the mini game sign-in API of the basic game service, your mini game will be able to allow players to quickly sign in with their HUAWEI IDs. The basic game service also provides HUAWEI ID identity verification and anti-addiction for minors.

#### Prerequisites

You have completed the [preparations](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/gameservice-gameplayer-minigame-preparation).

#### Service Process

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/99/v3/s24L7tq0Q9OraM_hhbz-HA/en-us_image_0000002800110376.png?HW-CC-KV=V1&HW-CC-Date=20261205T130458Z&HW-CC-Expire=31536000000&HW-CC-Sign=0B2CEBBA8AD47333FA86F5AFD12E20BBB61DEFD9AFE58B0E75900587472EE55E)

1. The player starts the mini game.
2. The mini game calls the [init()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-gameplayer#gameplayerinit-1) API to initialize Game Service Kit. After the initialization, the Huawei privacy agreement pop-up is displayed. Once the player accepts the terms, the process continues.
3. The mini game calls the [on()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-gameplayer#gameplayeronminigameaddictionprevented) API to register a listener for mini game anti-addiction events.
4. The mini game calls the [miniGameLogin()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-gameplayer#gameplayerminigamelogin) API. The mini game displays a welcome banner on the top of the screen. Game Service Kit returns information including **playerId** and **playerSign** to the mini game. In addition, Game Service Kit checks whether the player has completed identity verification and is an adult.
  - If the player has not completed identity verification, the miniGameLogin() API will automatically display the identity verification pop-up for the player.
  - If the player has completed identity verification and is identified as a minor, the miniGameLogin() API will then automatically detect their game playtime. If the player signs in to the mini game beyond the permitted time period, they will be forcibly signed out, and error code 1002000006 will be returned.

#### API Description

For details about the APIs, please refer to [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-gameplayer).

| API | Description |
| --- | --- |
| [init](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-gameplayer#gameplayerinit-1)(context: common.UIAbilityContext, callback: AsyncCallback<void>): void | Initializes Game Service Kit using the default context. This API uses a callback to return the result. |
| [on](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-gameplayer#gameplayeronminigameaddictionprevented)(type: 'miniGameAddictionPrevented', callback: Callback<string>): void | Listens for mini game anti-addiction events. This API uses a callback to return the result. |
| [off](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-gameplayer#gameplayeroffminigameaddictionprevented)(type: 'miniGameAddictionPrevented', callback?: Callback<string>): void | Cancels the listener for mini game anti-addiction events. |
| [miniGameLogin](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-gameplayer#gameplayerminigamelogin)(context: common.Context, loginParam: MiniGameLoginParam): Promise<MiniGamePlayer> | Signs in to the mini game. This API uses a promise to return the result. |

#### Development Procedure

#### Importing Modules

Import Game Service Kit and common modules.

```
import { gamePlayer } from '@kit.GameServiceKit';
import { common } from '@kit.AbilityKit';
import { hilog } from '@kit.PerformanceAnalysisKit';
import { BusinessError } from '@kit.BasicServicesKit';
import { window } from '@kit.ArkUI';
```

#### Performing Initialization

Call the [init()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-gameplayer#gameplayerinit-1) API to initialize Game Service Kit.

```
onWindowStageCreate(windowStage: window.WindowStage) {
  windowStage.loadContent('pages/index', (err, data) => {
    try {
      gamePlayer.init(this.context,()=>{
        hilog.info(0x0000, 'testTag', `Succeeded in initializing.`);
      });
    } catch (error) {
      let err = error as BusinessError;
      hilog.error(0x0000, 'testTag', `Failed to init. Code: ${err.code}, message: ${err.message}`);
    }
  });
}
```

#### Listening for Mini Game Anti-Addiction Events

Call the [on()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-gameplayer#gameplayeronminigameaddictionprevented) API to register a listener for mini game anti-addiction events.

```
private miniGameAddictionPreventedCallback(result: string) {
  // Exit the mini game.
}
// ...
// Call the on() API to register a listener for mini game anti-addiction events.
try {
  gamePlayer.on('miniGameAddictionPrevented', this.miniGameAddictionPreventedCallback);
} catch (error) {
  let err = error as BusinessError;
  hilog.error(0x0000, 'testTag', `Failed to register. Code: ${err.code}, message: ${err.message}`);
}
```

#### Signing In to the Mini Game

Call the [miniGameLogin()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-gameplayer#gameplayerminigamelogin) API to sign in to the mini game.

```
let context = this.getUIContext()?.getHostContext() as common.UIAbilityContext;
let request: gamePlayer.MiniGameLoginParam = {
  'gameAppId': '123xxx', // Mini game's app ID.
  'extraData': 'xxx' // Additional information, which must be in JSON string format.
};
try {
  gamePlayer.miniGameLogin(context, request).then((result: gamePlayer.MiniGamePlayer) => {
    if (result?.playerId) {
      hilog.info(0x0000, 'testTag', `Succeeded in logging in`);
    } else {
      hilog.error(0x0000, 'testTag', `Failed to login.`);
    }
  }).catch((error: BusinessError) => {
    hilog.error(0x0000, 'testTag', `Failed to login. Code: ${error.code}, message: ${error.message}`);
  });
} catch (error) {
  let err = error as BusinessError;
  hilog.error(0x0000, 'testTag', `Failed to login. Code: ${err.code}, message: ${err.message}`);
}
```

#### Canceling the Listener for Mini Game Anti-Addiction Events

Call the [off()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-gameplayer#gameplayeroffminigameaddictionprevented) API to cancel the listener for mini game anti-addiction events when the mini game exits.

```
// Cancel all listeners for the miniGameAddictionPrevented events.
try {
  gamePlayer.off('miniGameAddictionPrevented');
} catch (error) {
  let err = error as BusinessError;
  hilog.error(0x0000, 'testTag', `Failed to unregister. Code: ${err.code}, message: ${err.message}`);
}
```

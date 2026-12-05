---
title: "(Mandatory) Sign-In with a HUAWEI ID"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/gameservice-gameplayer-huawei
fileName: gameservice-gameplayer-huawei
lang: en
section: "Guides and API references > Guides > Application Services > Game Service Kit > (Mandatory) Basic Game Service > Game Sign-In > Online Game Sign-In"
updated: "2026-12-02 11:49:40"
---
# (Mandatory) Sign-In with a HUAWEI ID

After the integration, Huawei's platform assigns a player's **playerId**/**openId** on HarmonyOS 4 or earlier to their **gamePlayerId** on HarmonyOS 5.0 or later, enabling interoperability for account assets (such as the role, server information, and game progress information) across versions. This will not cause any changes to the HUAWEI IDs, your server, or database.

For HUAWEI IDs, the basic game service provides identity verification and anti-addiction for minors, and IAP Kit provides payment compliance control (for example, payment limits for minors).

#### Integration Policy

A game must integrate HUAWEI ID sign-in.

#### Preparations

#### Creating a Game

To release a game on AppGallery, you need to create a game app in AppGallery Connect. For details, please refer to [Creating a HarmonyOS App](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-create-app-0000002247955506). Relevant parameters need to be set as follows:

- **App type**: Select **HarmonyOS app**.
- **Level-1 app category**: Select **Game**

It is recommended that the name of the game package for official release not contain words such as **test** and **dev**.

#### Applying for Identity Verification by the National Press and Publication Administration

According to the Notice on Carrying Out the Interface Integration Work for the Online Game Anti-Addiction Identity Verification System issued by the National Press and Publication Administration, all game publishing and operating enterprises were required to complete interconnection with the [online game anti-addiction identity verification system](https://wlc.nppa.gov.cn/fcm_company/index.html#/login?redirect=/) before June 1, 2021, and obtain the **bizID** (game filing identification code). After that, you need to configure the game's **bizID** in AppGallery Connect so that Huawei can automatically connect the game to the National Press and Publication Administration's identity verification system and enable mandatory identity verification for the game. No additional development is required from developers.

#### Generating a Signing Certificate

The signing information, including the digital certificate and profile, can ensure the integrity of your game.

- Debugging phase: [Sign your app manually](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-signing-manual), [request a debug certificate](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-debug-cert-0000002283256797), and [request a debug profile](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-debug-profile-0000002248181278).
- Release phase: [Sign your app manually](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-signing-manual), [request a release certificate](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-release-cert-0000002283336729), and [request a release profile](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-release-profile-0000002248341090).

#### Configuring a Signing Certificate Fingerprint

AppGallery Connect automatically generates a public key for the certificate and calculates the SHA-256 fingerprint. You need to obtain and configure the SHA-256 fingerprint in AppGallery Connect. Each game can add a maximum of four signing certificate fingerprints. For details, please refer to [Configuring a Public Key Fingerprint](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-cert-fingerprint-0000002278002933).

Add the fingerprint of the debug certificate in the debugging phase, and add the fingerprint of the release certificate in the release phase.

#### Configuring the App ID and Client ID

1. Sign in to [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html), choose **Development and services**, select your project and game, and obtain the app ID and client ID under **App information**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f1/v3/eeNqaoFvRTiLYWMp5LJdxQ/en-us_image_0000002800110364.png?HW-CC-KV=V1&HW-CC-Date=20261205T130458Z&HW-CC-Expire=31536000000&HW-CC-Sign=8803EF426D48641B5784F086E963F0D6394AC548C055DC6FBA1DD1704201A3A8)
2. In the **module.json5** file of the **entry** module in the project, add **metadata**, configure **client_id** and **app_id** in **metadata**, and add **requestPermissions** to configure the network permission. The sample code is as follows:
  ```
  "module": {
    "name": "entry",
    "type": "xxx",
    "description": "xxxx",
    "mainElement": "xxxx",
    "deviceTypes": [],
    "pages": "xxxx",
    "abilities": [],
    "metadata": [ // Configure the following information:
      {
        "name": "client_id",
        "value": "xxxxxx" // Set it to the client ID obtained in the preceding step.
      },
      {
        "name": "app_id",
        "value": "xxxxxx" // Set it to the app ID obtained in the preceding step.
      }
    ],
    "requestPermissions": [ // Configure the network permission.
      {
        "name": "ohos.permission.INTERNET"
      }
    ]
  }
  ```

#### Configuring the App ID Mapping

To implement game asset sharing between HarmonyOS 5.0 or later and HarmonyOS 4 or earlier, you need to configure the app ID mapping before releasing your game.

When configuring the mapping, ensure that the player ID type (**playerId**/**openId**) of the game on HarmonyOS 4 or earlier is correct to ensure the accuracy of data inheritance.

If the app ID mapping is missing or incorrectly configured, account assets may fail to be shared.

1. Sign in to [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html), choose **Development and services**, select your project and game, choose **Build** > **Game Service** from the navigation pane on the left, and click **New Configuration**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3f/v3/lXnnx96bS_SYZK2iEMwyuw/en-us_image_0000002828550259.png?HW-CC-KV=V1&HW-CC-Date=20261205T130458Z&HW-CC-Expire=31536000000&HW-CC-Sign=B59BA1BCE8D514E8C309E9B4184F86BA2713284BA9605C627F18D091B12C6F52)
2. In the **Adding configuration information** dialog box, set the parameters and click **Next step**.
  Ensure that the mapping between the game (in HAP format) and the game (in APK format) is correctly configured. If you select a game of an incorrect type, a dialog box will be displayed, prompting you to select the correct game.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/56/v3/imO_8QEJQ4GVw-uIuAmdbg/en-us_image_0000002828670189.png?HW-CC-KV=V1&HW-CC-Date=20261205T130458Z&HW-CC-Expire=31536000000&HW-CC-Sign=5526EDACE2A5078B7210C032BF089DFCB7F5DE574E1E12A0BEDC5BEA7FD2C78D)
  | Item | Description |
  | --- | --- |
  | HarmonyOS 5.0 and above game | Select the game (in HAP format) to be released. |
  | HarmonyOS 4 and below game | Select the corresponding game (in APK format) that has been released or is to be released. If there is no game to be released, create a draft game (in APK format) first. |
3. In the displayed dialog box, set the parameters and click **Next step**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8a/v3/Wg1QubXfQr2yVSf3fdhvpQ/en-us_image_0000002800270298.png?HW-CC-KV=V1&HW-CC-Date=20261205T130458Z&HW-CC-Expire=31536000000&HW-CC-Sign=5DF2C9E71F1DDB1E2F5BCD03664B45B60EAD2C28A500A3D54097A969A28B4509)
  | Item | Description |
  | --- | --- |
  | Type of the player ID that supports data inheritance | Select the player ID type for the game running on HarmonyOS 4 or earlier. - **playerId**: Select **playerId** if the game running on HarmonyOS 4 or earlier uses **playerId** as the player ID. In this case, the player ID on HarmonyOS 5.0 or later will follow this rule: gamePlayerId = playerId. - **openId**: Select **openId** in any of the following cases: - Case 1: The game running on HarmonyOS 4 or earlier uses **openId** as the player ID. - Case 2: The game running on HarmonyOS 4 or earlier uses **unionId** as the player ID. In this case, also select **UnionId is used** and obtain **unionId** through **gamePlayerId** (**openId**) using the API for [converting an ID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-convertid). If no player record is found for the retrieved **unionId**, the current player is a new user of the game running on HarmonyOS 5.0 or later. - Case 3: Some games running on HarmonyOS 4 or earlier are in a transition period from **playerId** to **openId**, resulting in **mixed player ID usage**. For example, player A may use **openId**, while player B uses **playerId**. If a player record cannot be found based on **gamePlayerId**, you can use the API for [converting an ID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-convertid) to obtain **playerId** through **gamePlayerId** (**openId**). If the retrieved **playerId** matches a player record on the game side, the player is a user on HarmonyOS 4 or earlier who uses **playerId** as the ID. Otherwise, the player is a new user in the game running on HarmonyOS 5.0 or later. - Case 4: The game running on HarmonyOS 4 or earlier has not been released. |
  | To achieve data inheritance for games running on HarmonyOS 4 or earlier that utilize **unionId**, conversion processing is required. | If the game running on HarmonyOS 4 or earlier uses **unionId** as the player ID, select **UnionId is used**. |
  Player IDs are case sensitive. For example, **gamePlayerId=xxx** and **gamePlayerId=XXX** indicate two different players.
4. (Optional) Enter the callback address of your server. The callback address must support HTTPS and have a valid commercial certificate. Click **OK** to submit the app ID mapping for approval.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3c/v3/iwbiXL39Q3K8DiSJ8HHr9A/en-us_image_0000002800110366.png?HW-CC-KV=V1&HW-CC-Date=20261205T130458Z&HW-CC-Expire=31536000000&HW-CC-Sign=DFB14A146DD013FA9A133D459082405EBE61E26BBDC8211329A1C1D10F045C14)
  If a user deletes their HUAWEI ID, the Huawei game server will send an event notification to your server, instructing your game to clear the account data.
5. Any exceptions will be indicated in red text, as shown in the following figure. In this case, you are advised to click **Cancel** and reconfigure the mapping. If you ignore the exceptions and click **OK** to continue submitting, the mapping may be rejected.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/99/v3/oi5ji5BQRRKhTaSNOzagxQ/en-us_image_0000002828550261.png?HW-CC-KV=V1&HW-CC-Date=20261205T130458Z&HW-CC-Expire=31536000000&HW-CC-Sign=09DE078F641878C91E1A2EEFC128DFA42A4F04555C69170E869F68C233FE5F41)
6. After you submit your request, it will take 1–3 working days for Huawei staff to complete the review. If you want to reconfigure the app ID mapping after it has taken effect, submit a deletion request for the mapping first.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b6/v3/UNtZiMRhT7GlpaxIncPAZg/en-us_image_0000002828670191.png?HW-CC-KV=V1&HW-CC-Date=20261205T130458Z&HW-CC-Expire=31536000000&HW-CC-Sign=DA651F4397E0FFD1428215E459E3041EA8859A6C294EAAAC458BF11406F52153)
  The review result of the app ID mapping configuration or deletion request will be sent to you through the interaction center or email.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1b/v3/IOah75a2QNKuHSqddoeeBQ/en-us_image_0000002800270300.png?HW-CC-KV=V1&HW-CC-Date=20261205T130458Z&HW-CC-Expire=31536000000&HW-CC-Sign=CF7F7D432FB0D5ED24BF2C6352478BABDA1E6E0D2E8B37533B8C0480B28EB7B2)

#### Service Process

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/25/v3/nKTyo7ikQAGrtJWqxAifOw/en-us_image_0000002800110368.png?HW-CC-KV=V1&HW-CC-Date=20261205T130458Z&HW-CC-Expire=31536000000&HW-CC-Sign=5A3413FFA1EF481DC71B4F77D0AFDA58D4CFB89FFCF79F4FF2E03AE61CDB4B99)

1. The player launches the game.
2. The game calls the [init](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-gameplayer#gameplayerinit-1) API to initialize Game Service Kit. After the initialization, the Statement About HUAWEI Game Services and Privacy is displayed. Once the player accepts the terms, the process continues.
3. The game calls the [on](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-gameplayer#gameplayeronplayerchanged) API to register an event listener. If a [PlayerChangedEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-gameplayer#playerchangedevent) is detected, the game should clear the local cache, call the [unionLogin](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-gameplayer#gameplayerunionlogin) API again, and set **showLoginDialog** to **true** to display the multi-provider sign-in panel again.
4. The game calls the [unionLogin](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-gameplayer#gameplayerunionlogin) API.
  You are advised to use session caching to store the sign-in status so that the game does not need to call the [unionLogin](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-gameplayer#gameplayerunionlogin) API for the player's next sign-in. However, the [verifyLocalPlayer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-gameplayer#gameplayerverifylocalplayer) API still needs to be called.
5. The game displays the multi-provider sign-in panel to the player.
6. The player chooses to sign in with their HUAWEI ID.
7. The game displays a welcome banner at the top of the screen. Game Service Kit returns the information to the game, including **accountName** (**hw_account** for HUAWEI ID sign-in), **accountIdentifier** (**hw_account** for HUAWEI ID sign-in), and **gamePlayerId**.
8. **[Asynchronous process]** Verify player information. You are advised to verify player information on the server. If the game does not have a server, skip the step.
  1. The game calls the createLoginWithHuaweiIDRequest API to obtain an authorization code for server-side verification.
    The authorization code is valid only for 5 minutes and can be used only once.
  2. The game uploads information such as the authorization code and gamePlayerId to your server.
  3. Your server sends a request containing the authorization code to the API for obtaining a user-level credential to obtain an access token.
  4. Your server uses the access token to request the API for obtaining the player ID to obtain gamePlayerId.
  5. Your server verifies the consistency between gamePlayerId obtained from the Huawei game server and gamePlayerId obtained from the game client. If the verification fails, the player will be forced to exit the game even if they have passed the compliance verification.
9. The game calls the [verifyLocalPlayer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-gameplayer#gameplayerverifylocalplayer) API to verify the identity verification status and minor anti-addiction information of the HUAWEI ID signed in on the current device. After the verification is successful, the player enters the game. If the verification fails, handle the error based on the returned [error code](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-gameservice).
10. If the player creates a role in the game, it is recommended that the game call the [savePlayerRole](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-gameplayer#gameplayersaveplayerrole) API to report the role information.
  If the game has no server roles or is limited to a single server role, it is recommended that the player be allowed to enter the game directly, without having to tap the game entering button or select a server role.

#### API Description

For details about the APIs, please refer to [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-gameplayer).

| API | Description |
| --- | --- |
| [init](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-gameplayer#gameplayerinit-1)(context: common.UIAbilityContext, callback: AsyncCallback<void>): void | Initializes Game Service Kit when the game is launched. This API must be called before other APIs are called. This API uses an asynchronous callback to return the result. |
| [on](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-gameplayer#gameplayeronplayerchanged)(type: 'playerChanged', callback: Callback<PlayerChangedResult>): void | Listens for player change events. This API uses an asynchronous callback to return the player changes. |
| [unionLogin](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-gameplayer#gameplayerunionlogin)(context: common.UIAbilityContext, loginParam: UnionLoginParam): Promise<UnionLoginResult> | Enables sign-in with either a HUAWEI ID or an official game account. This API uses a promise to return the result. |
| [verifyLocalPlayer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-gameplayer#gameplayerverifylocalplayer)(context: common.UIAbilityContext, thirdUserInfo: ThirdUserInfo): Promise<void> | Verifies compliance, including the identity verification status and anti-addiction information of the HUAWEI ID signed in on the current device. This API uses a promise to return the result. |
| [savePlayerRole](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-gameplayer#gameplayersaveplayerrole)(context: common.UIAbilityContext, request: GSKPlayerRole): Promise<void> | Saves the role information to the Huawei game server using the default context. This API uses a promise to return the result. |

#### Development Procedure

#### API Call Process

The following figure shows the API call process for integrating HUAWEI ID sign-in.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c5/v3/8jrt0cWoR_u4P1YnSQjPgg/en-us_image_0000002828550263.png?HW-CC-KV=V1&HW-CC-Date=20261205T130458Z&HW-CC-Expire=31536000000&HW-CC-Sign=92261637E1C7A0503D575441C9CF81CF2AF712CEE889ABC7ED6E5009DDF6182D)

#### Importing Modules

Import the Account Kit module, Game Service Kit module, and related common modules.

```
import { authentication } from '@kit.AccountKit';
import { gamePlayer } from '@kit.GameServiceKit';
import { common } from '@kit.AbilityKit';
import { hilog } from '@kit.PerformanceAnalysisKit';
import { Callback, BusinessError } from '@kit.BasicServicesKit';
import { window } from '@kit.ArkUI';
import { util } from '@kit.ArkTS';
```

#### Performing Initialization

Call the [init](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-gameplayer#gameplayerinit-1) API to initialize Game Service Kit.

- The class calling this API must extend **UIAbility**, and the context must be obtained only after the page has successfully loaded in the **onWindowStageCreate** lifecycle method.
- Your game can call other APIs only after successfully calling the [init](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-gameplayer#gameplayerinit-1) API. Otherwise, your game release request will be rejected.

```
onWindowStageCreate(windowStage: window.WindowStage) {
  windowStage.loadContent('pages/index', (err, data) => {
    try {
      gamePlayer.init(this.context, ()=>{
        hilog.info(0x0000, 'testTag', `Succeeded in initializing.`);
      });
    } catch (error) {
      let err = error as BusinessError;
      hilog.error(0x0000, 'testTag', `Failed to init. Code: ${err.code}, message: ${err.message}`);
    }
  });
}
```

After the initialization, the Statement About HUAWEI Game Services and Privacy is displayed. Once the user accepts the terms, the process continues.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c7/v3/gAFnFPPUQ9-VXhfEKDg7DQ/en-us_image_0000002828670193.png?HW-CC-KV=V1&HW-CC-Date=20261205T130458Z&HW-CC-Expire=31536000000&HW-CC-Sign=C5E3CB16C339A1A9BF10D9964754BCD1DA3A0615F3BDFA3AF7A96550A6DD0413)

If the current HUAWEI ID has already agreed to the Statement About HUAWEI Game Services and Privacy, games that use this HUAWEI ID for sign-in will no longer display this pop-up.

#### Registering an Event Listener

Call the [on](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-gameplayer#gameplayeronplayerchanged) API to register the [PlayerChangedEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-gameplayer#playerchangedevent) listener to detect account changes during gameplay in a timely manner.

```
private onPlayerChangedEventCallback(result: gamePlayer.PlayerChangedResult) {
  if (result.event === gamePlayer.PlayerChangedEvent.SWITCH_GAME_ACCOUNT) {
     // ...
    // The game account has been switched. After the local cache is cleared, call the unionLogin API again.
  }
}
// ...
// Call the on API to register the playerChanged event listener.
try {
  gamePlayer.on('playerChanged', this.onPlayerChangedEventCallback);
  hilog.info(0x0000, 'testTag', `Succeeded in registering.`);
} catch (error) {
  let err = error as BusinessError;
  hilog.error(0x0000, 'testTag', `Failed to register. Code: ${err.code}, message: ${err.message}`);
}
```

Currently, account changes can be detected in scenarios listed in the following table.

| No. | Scenario | Measure to Be Taken |
| --- | --- | --- |
| Scenario 1 | The player taps **Manage** > **Switch users** or **Manage** > **X** on the welcome banner. For details, please refer to [Managing Game Accounts on the Welcome Banner](#managing-game-accounts-on-the-welcome-banner). | If an account change is detected, the game should clear the local cache (session or other user cache) and then call the [unionLogin](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-gameplayer#gameplayerunionlogin) API (with **showLoginDialog** set to **true**) to display the multi-provider sign-in panel. |
| Scenario 2 | After the user switches to another HUAWEI ID, the game restarts and calls **verifyLocalPlayer** instead of **unionLogin**. In this case, the **verifyLocalPlayer** API returns error code [1002000015](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-gameservice#section1002000015-the-player-information-is-invalid) and triggers the **on** callback. | If an account change is detected, the game should clear the local cache (session or other user cache) and then call the [unionLogin](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-gameplayer#gameplayerunionlogin) API (with **showLoginDialog** set to **true**) to display the multi-provider sign-in panel. |

#### Displaying the Multi-Provider Sign-in Panel

Call the [unionLogin](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-gameplayer#gameplayerunionlogin) API to display the multi-provider sign-in panel.

```
let context = this.getUIContext()?.getHostContext() as common.UIAbilityContext;
let thirdAccountInfo1: gamePlayer.ThirdAccountInfo = {
  'accountName': 'testName1', // Display name of the game's official account sign-in option on the multi-provider sign-in panel. It is recommended that you provide a specific name such as "Sign in with xx account" or "Sign in with xx pass" (for example, "Sign in with Let's play account"), rather than using ambiguous names like "Sign in with official account". If the game supports multiple languages, determine the current language and pass the corresponding localized account name.
  'accountIcon': $r('app.media.icon'), // Icon resource information of the official game account. The total icon size cannot exceed 35 KB.
  'accountIdentifier': 'testIdentifier1', // Unique identifier of the current account. It is used to identify the account and determine the account selected by the player during sign-in result processing.
  'isOnTop': true // Indicates whether the current account is pinned to the top. Only the first account with isOnTop set to true will be pinned to the top.
};
let request: gamePlayer.UnionLoginParam = {
  showLoginDialog: false, // Indicates whether to display the multi-provider sign-in panel. The value true indicates that the panel is forcibly displayed. The value false indicates that the sign-in method selected by the player last time is preferentially used and the multi-provider sign-in panel is not forcibly displayed. If the player is signing in for the first time or has reinstalled the game, the sign-in panel will be displayed.
  thirdAccountInfos: [
    thirdAccountInfo1 // If the game does not have an official package or official account system, pass an empty array.
  ]
};
try {
  gamePlayer.unionLogin(context, request).then((result: gamePlayer.UnionLoginResult) => {
    hilog.info(0x0000, 'testTag', `Succeeded in logging in: ${result?.accountName}`);
  }).catch((error: BusinessError) => {
    hilog.error(0x0000, 'testTag', `Failed to login. Code: ${error.code}, message: ${error.message}`);
  });
} catch (error) {
  let err = error as BusinessError;
  hilog.error(0x0000, 'testTag', `Failed to login. Code: ${err.code}, message: ${err.message}`);
}
```

The multi-provider sign-in panel uses a unified official style and does not support customization.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fb/v3/lsTjlpHfQ0GCFYnoSV0SJQ/en-us_image_0000002828670187.png?HW-CC-KV=V1&HW-CC-Date=20261205T130458Z&HW-CC-Expire=31536000000&HW-CC-Sign=E740FF4E77BF7AED1CE9E322EA75B8E884DAB8ED16E39C9FE6E85B63FACEB8DD)

After the player completes sign-in, a welcome banner is displayed at the top of the screen. Information, including **accountName** (**hw_account** for HUAWEI ID sign-in), **accountIdentifier** (**hw_account** for HUAWEI ID sign-in), and **gamePlayerId**, is returned to the game.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/70/v3/WU74XXVPT1usvsZ1A7NWDQ/en-us_image_0000002800270302.png?HW-CC-KV=V1&HW-CC-Date=20261205T130458Z&HW-CC-Expire=31536000000&HW-CC-Sign=8C2C2849A1AA452716C2D0B6629FA7A21F2D5B1801771256D0937C5AA7FDF7BA)

The obtained value of **gamePlayerId** (on HarmonyOS 5.0 or later) is the same as that of **openId**/**playerId** (on HarmonyOS 4 or earlier). You can use **gamePlayerId** to implement account asset interoperability between the game running on HarmonyOS 5.0 or later and that running on HarmonyOS 4 or earlier.

If a player record is found on your server, the player is not a new user. If no player record is found, the player is considered new. You can create a new game account for the player on HarmonyOS 5.0 or later.

#### [Asynchronous Operation] Verifying Player Information

Because the **gamePlayerId** returned by the [unionLogin](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-gameplayer#gameplayerunionlogin) API may be at risk of tampering, you are advised to verify the player information on your server. Specifically, compare the **gamePlayerId** obtained from your server with the **gamePlayerId** returned by the [unionLogin](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-gameplayer#gameplayerunionlogin) API to ensure consistency. If no server is available, this verification is not required.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/17/v3/_AC73fVsTVCzOF9vfTpl-g/en-us_image_0000002800110370.png?HW-CC-KV=V1&HW-CC-Date=20261205T130458Z&HW-CC-Expire=31536000000&HW-CC-Sign=A26BEAE58975F0DF60E3201CE7469D957C401FA6E3084841C3609311672ABFC9)

1. Call [createLoginWithHuaweiIDRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication#createloginwithhuaweiidrequest) to create an authentication request and set parameters.
  ```
  // Create an authentication request and set parameters.
  let loginRequest = new authentication.HuaweiIDProvider().createLoginWithHuaweiIDRequest();
  loginRequest.state = util.generateRandomUUID();
  ```
  Call the [executeRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication#executerequest) method of the [AuthenticationController](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication#authenticationcontroller) object to execute the authentication request, and process the authentication result in the callback to obtain the authorization code.
  The authorization code is valid only for 5 minutes and can be used only once.
  ```
  // Execute the authentication request.
  try {
    let controller = new authentication.AuthenticationController(this.getUIContext()?.getHostContext());
    controller.executeRequest(loginRequest, (err, data) => {
      if (err) {
        hilog.error(0x0000, 'testTag', `Failed to login. Code: ${err.code}, message: ${err.message}`);
        return;
      }
      let loginWithHuaweiIDResponse = data as authentication.LoginWithHuaweiIDResponse;
      let state = loginWithHuaweiIDResponse.state;
      if (state != undefined && loginRequest.state != state) {
        hilog.error(0x0000, 'testTag', `Failed to login. State is different.`);
        return;
      }
      hilog.info(0x0000, 'testTag', `Succeeded in logging in.`);
      let loginWithHuaweiIDCredential = loginWithHuaweiIDResponse.data!;
      let authorizationCode = loginWithHuaweiIDCredential.authorizationCode;
      // Handle the authorization code.
    });
  } catch (error) {
    let err = error as BusinessError;
    hilog.error(0x0000, 'testTag', `Failed to login. Code: ${err.code}, message: ${err.message}`);
  }
  ```
2. The game sends the **gamePlayerId** returned by the [unionLogin](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-gameplayer#gameplayerunionlogin) API to your server.
3. Your server sends a request containing the authorization code to the API for [obtaining a user-level credential](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-obtain-user-token) to obtain an access token.
  An access token is valid for only 60 minutes. When the access token has expired or is about to expire, as indicated by the [returned NSP_STATUS error code](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-get-token-info#http-response-codes), request a new access token from the Account Kit server using a refresh token (valid for 180 days) through the API for [obtaining a user-level credential](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-obtain-user-token).
4. Call the API for [obtaining the player ID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-getplayerinfo) with the access token to obtain **gamePlayerId** from the Huawei server.
5. Verify the player information using **gamePlayerId** returned by the Huawei server and that provided in step **2**.
  If the two **gamePlayerId** values are the same, the player ID verification is successful and the player is allowed to enter the game. If the verification fails, the player will be forced to exit the game even if they have passed the compliance verification.

#### Performing Compliance Verification

Call the [verifyLocalPlayer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-gameplayer#gameplayerverifylocalplayer) API to verify the identity verification status and minor anti-addiction information of the HUAWEI ID signed in on the current device. After successful verification, the player enters the game.

```
let context = this.getUIContext()?.getHostContext() as common.UIAbilityContext;
// ThirdUserInfo indicates the player compliance information. It is required if the player signs in to the game using an official game account. You do not need to pass this information if the player signs in with their HUAWEI ID.
let request: gamePlayer.ThirdUserInfo = {
  thirdOpenId: '123xxxx', // Official game account ID. Leave this parameter empty when HUAWEI ID sign-in is used.
  isRealName: true // Indicates whether the player has completed identity verification. The value true indicates yes and the value false indicates no. This parameter is not required when HUAWEI ID sign-in is used.
};
try {
  gamePlayer.verifyLocalPlayer(context, request).then(() => {
    hilog.info(0x0000, 'testTag', `Succeeded in verifying.`);
  }).catch((error: BusinessError) => {
    hilog.error(0x0000, 'testTag', `Failed to verify. Code: ${error.code}, message: ${error.message}`);
  });
} catch (error) {
  let err = error as BusinessError;
  hilog.error(0x0000, 'testTag', `Failed to verify. Code: ${err.code}, message: ${err.message}`);
}
```

For HUAWEI IDs, the basic game service provides identity verification and anti-addiction for minors, and IAP Kit provides payment compliance control (for example, payment limits for minors).

| Compliance Verification | Item | National Policy | Solution |
| --- | --- | --- | --- |
| HUAWEI ID identity verification | Check whether the HUAWEI ID signed in on the device has completed identity verification. | In accordance with relevant laws and regulations, all online game players must register and sign in with valid and authentic identity information. | When a player signs in with a HUAWEI ID that has not completed identity verification, the basic game service will display a pop-up prompting them to complete the process. If the player cancels identity verification, error code [1002000004](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-gameservice#section1002000004-identity-verification-is-required-but-the-player-cancels-it-or-identity-verification-has-not-been-performed) will be returned. |
| Anti-addiction for minors | Check whether a HUAWEI ID that has completed identity verification and is identified as belonging to a minor signs in to the game within the permitted time period. | In accordance with the latest regulations of the National Press and Publication Administration, all online game enterprises can provide minors with only 1 hour of online game services from 20:00 to 21:00 on Fridays, Saturdays, Sundays, and statutory holidays. No online game services can be provided to minors in any form in other time periods. | - If a HUAWEI ID that has completed identity verification and is identified as belonging to a minor signs in during the permitted time period, the basic game service displays a pop-up at 21:00, informing the player that their game time has ended. The player will then be forcibly signed out, and error code [1002000006](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-gameservice#section1002000006-the-player-is-a-minor-and-the-current-time-is-not-within-the-permitted-game-duration) will be returned. - If a HUAWEI ID that has completed identity verification and is identified as belonging to a minor signs in beyond the permitted time period, the basic game service displays a pop-up, informing the player that they are not allowed to play. The player will then be forcibly signed out, and error code [1002000006](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-gameservice#section1002000006-the-player-is-a-minor-and-the-current-time-is-not-within-the-permitted-game-duration) will be returned. |
| Payment limits for minors | Check whether a HUAWEI ID that has completed identity verification and is identified as belonging to a minor is subject to payment limits. | In accordance with the latest regulations of the National Press and Publication Administration, online game companies are prohibited from offering paid game services to users under the age of 8. For paid game services provided by the same online game company: users aged 8–15 are limited to a top-up amount of CNY50 per transaction and CNY200 per month in total; users aged 16–17 are limited to a top-up amount of CNY100 per transaction and CNY400 per month in total. | If a HUAWEI ID that has completed identity verification and is identified as belonging to a minor exceeds the in-game payment limit, IAP Kit will display a pop-up, indicating that the spending restriction has been exceeded. When a user uses Huawei in-app purchases, Huawei will automatically enforce payment limit controls according to the requirements of the National Press and Publication Administration. No action is required from you in this case. |

#### Submitting Player Role Information

You are advised to integrate this function.

After a player successfully signs in to the game and selects a role and server, the game submits the role information to the Huawei game server. This information supports subsequent role-based joint-operations planning, enabling a better player experience and richer capabilities.

Call the [savePlayerRole](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-gameplayer#gameplayersaveplayerrole) API to report the role information to the Huawei game server.

If your game does not have a role system, pass **'0'** for **roleId** and **'default'** for **roleName**. Do not pass **""** or **null**.

```
let context = this.getUIContext()?.getHostContext() as common.UIAbilityContext;
let request: gamePlayer.GSKPlayerRole = {
  roleId: '123', // Player role ID. If the game does not have a role system, set this parameter to '0'. The value cannot be "" or null.
  roleName: 'Jason', // Player role name. If the game does not have a role system, set this parameter to 'default'. The value cannot be "" or null.
  serverId: '456',
  serverName: 'Zhangshan',
  gamePlayerId: '789', // Pass the actually obtained value of gamePlayerId.
  thirdOpenId: '123' // This field does not need to be passed for HUAWEI ID sign-in. If an official game account is used to sign in to your game, pass the actually obtained value of thirdOpenId.
};
try {
  gamePlayer.savePlayerRole(context, request).then(() => {
    hilog.info(0x0000, 'testTag', `Succeeded in saving.`);
  });
} catch (error) {
  let err = error as BusinessError;
  hilog.error(0x0000, 'testTag', `Failed to save. Code: ${err.code}, message: ${err.message}`);
}
```

#### Managing Game Accounts on the Welcome Banner

This is not required for games that do not involve role trading or do not allow multiple game accounts per player.

For games that allow role trading or allow multiple game accounts per player, the **Manage** button will be displayed on the top welcome banner after a player successfully signs in.

To enable players to switch or delete a game account by tapping **Manage** > **Manage game accounts** on the top welcome banner, implement the following:

1. Implement the [on](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-gameplayer#gameplayeronplayerchanged) API callback to clear the game sign-in cache.
2. Call the [unionLogin](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-gameplayer#gameplayerunionlogin) API again in the [on](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-gameplayer#gameplayeronplayerchanged) API callback and set **showLoginDialog** to **true** to forcibly display the multi-provider sign-in panel, allowing the player to choose to sign in with a HUAWEI ID or an official game account.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cb/v3/FB4KtqT0RaeimExOtx7krw/en-us_image_0000002828550265.png?HW-CC-KV=V1&HW-CC-Date=20261205T130458Z&HW-CC-Expire=31536000000&HW-CC-Sign=44FC6102A1287E3C2F9CC56BA8DF5F9417CBAFE6B50F7DB2DC532C539CD38F4B)

---
title: "Sign-In with an Official Game Account"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/gameservice-gameplayer-official
fileName: gameservice-gameplayer-official
lang: en
section: "Guides and API references > Guides > Application Services > Game Service Kit > (Mandatory) Basic Game Service > Game Sign-In > Online Game Sign-In"
updated: "2026-12-02 11:49:40"
---
# Sign-In with an Official Game Account

To enable progress transfer from other systems (for example, HarmonyOS 4 or earlier) to HarmonyOS 5.0 or later, the basic game service allows players to sign in to the game running on HarmonyOS 5.0 or later with an official game account.

#### Integration Policy

If your game has an official package and its own official account system, it must support official game account sign-in.

#### Service Process

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/82/v3/7EYPfW9wTdKlSH2GoH5kcg/en-us_image_0000002828670195.png?HW-CC-KV=V1&HW-CC-Date=20261205T130458Z&HW-CC-Expire=31536000000&HW-CC-Sign=9CBB3E903CD9DD1AE28A3E2568FF8FC1618CB851250D321F1EF6F8D448BE2E5E)

1. The player launches the game.
2. The game calls the [init()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-gameplayer#gameplayerinit-1) API to initialize Game Service Kit. After the initialization, the Statement About HUAWEI Game Services and Privacy is displayed. Once the player accepts the terms, the process continues.
3. The game calls the [on()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-gameplayer#gameplayeronplayerchanged) API to register an event listener. If the **playerChanged** event is detected, the game clears the local cache and then executes the **unionLogin()** sign-in logic.
4. The game calls the [unionLogin()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-gameplayer#gameplayerunionlogin) API.
  You are advised to use session caching to store the sign-in status so that the game does not need to call the **unionLogin()** API for the player's next sign-in. However, the [verifyLocalPlayer()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-gameplayer#gameplayerverifylocalplayer) API still needs to be called.
5. The game displays the multi-provider sign-in panel to the player.
6. The player chooses to sign in with their official game account.
7. The game obtains information such as **accountName**.
8. You need to implement identity verification, anti-addiction for minors, and payment compliance control for the official game account.
9. The game calls the [verifyLocalPlayer()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-gameplayer#gameplayerverifylocalplayer) API to implement identity verification and anti-addiction for minors for the HUAWEI ID. The player enters the game after both their official game account and HUAWEI ID pass the compliance verification. If either of the accounts fails the verification, the player is not allowed to enter the game. If the verification fails, handle the error based on the returned [error code](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-gameservice).

#### API Description

For details about the APIs, please refer to [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-gameplayer).

| API | Description |
| --- | --- |
| [init](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-gameplayer#gameplayerinit-1)(context: common.UIAbilityContext, callback: AsyncCallback<void>): void | Initializes Game Service Kit when the game is launched. This API must be called before other APIs are called. This API uses an asynchronous callback to return the result. |
| [on](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-gameplayer#gameplayeronplayerchanged)(type: 'playerChanged', callback: Callback<PlayerChangedResult>): void | Listens for player change events. This API uses an asynchronous callback to return the player changes. |
| [unionLogin](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-gameplayer#gameplayerunionlogin)(context: common.UIAbilityContext, loginParam: UnionLoginParam): Promise<UnionLoginResult> | Enables sign-in with either a HUAWEI ID or an official game account. This API uses a promise to return the result. |
| [verifyLocalPlayer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-gameplayer#gameplayerverifylocalplayer)(context: common.UIAbilityContext, thirdUserInfo: ThirdUserInfo): Promise<void> | Verifies compliance, including the identity verification status and anti-addiction information of the HUAWEI ID signed in on the current device. This API uses a promise to return the result. |

#### Development Procedure

Before integrating official game account sign-in, integrate HUAWEI ID sign-in by referring to [Preparations](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/gameservice-gameplayer-huawei#preparations) and [Development Procedure](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/gameservice-gameplayer-huawei#development-procedure).

#### API Call Process

The following figure shows the API call process for integrating official game account sign-in.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/27/v3/GR_VjTJaSP-x_v17KKov9Q/en-us_image_0000002800270304.png?HW-CC-KV=V1&HW-CC-Date=20261205T130458Z&HW-CC-Expire=31536000000&HW-CC-Sign=F8EF7A14E587FFB460501BF53500E560A4AC2B0E45C04225C5E3C1C092A360A9)

#### Performing Compliance Verification

When your game provides official game account sign-in, you must implement identity verification, anti-addiction for minors, and payment compliance control for official game account sign-in by yourself.

- When users sign in with the official game account, devices running HarmonyOS 5.0 or later have an additional requirement: the device's basic game service will perform identity verification and anti-addiction for minors based on the HUAWEI ID signed in on the device. **Even so, you still need to implement identity verification, anti-addiction for minors, and payment compliance control for official game account sign-in (for example, determining the minor payment limit based on the age associated with the official game account).**
- A player can enter the game only if both the HUAWEI ID and the official game account pass the compliance verification. If either of the accounts fails the verification, the player is not allowed to enter the game or complete a payment.

#### Performing an In-Game Account Switch

Since **showLoginDialog** is set to **false** and the last used sign-in account is used by default for players for their non-first sign-ins, you need to add a button for switching accounts in the game. When a player taps the button, the multi-provider sign-in panel is forcibly displayed, allowing the player to reselect their sign-in account (HUAWEI ID or official game account).

1. It is recommended that a button for switching accounts be provided for players in the game.
2. When a player taps the account switching button, the game calls the [unionLogin()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-gameplayer#gameplayerunionlogin) API and sets **showLoginDialog** to **true** to forcibly display the multi-provider sign-in panel, allowing the player to choose to sign in with a HUAWEI ID or an official game account.
